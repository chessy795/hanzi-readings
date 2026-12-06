"""Pilot: how well does a Chinese character's reading in one language predict its reading in another?
Mandarin, Cantonese, Korean, from data already on disk. Design fixed before looking at results:
  - one character set for every cell: characters used in KRDict hanja words that have a reading in all three languages
  - primary reading per character (pypinyin first reading; ToJyutping first reading; Korean = most common reading in
    non-initial position of a word, because the initial-sound rule changes some word-initial readings)
  - prediction = majority vote: target value most often seen with the source key in the training characters; keys back
    off from specific to general, and a key is used only with 3 or more training characters
  - 10-fold cross-validation over characters; baseline = always guess the target's most common value
  - segments (onset, rime, whole syllable without tone) and tone scored separately
usage: python -I -X utf8 pilot.py      out: PILOT_RESULTS.md, readings_pilot.csv"""
import json, random, re, collections
import ToJyutping
from pypinyin import pinyin, Style

KO = 'C:/Users/mwp5a/claude/yt_lang_ext/ext/data/read_ko.json'
HAN = re.compile(r'^[\u3400-\u9fff\uf900-\ufaff]+$')
CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
JONG = [''] + list('ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ')
O = []


def ko_parts(s):  # hangul syllable -> (onset, rime, tone)
    n = ord(s) - 0xAC00
    return CHO[n // 588], JUNG[(n % 588) // 28] + JONG[n % 28], ''


def zh_parts(ch):
    full = pinyin(ch, style=Style.TONE3, heteronym=True, neutral_tone_with_five=True)[0]
    if not full or not re.match(r'^[a-zü]+[1-5]$', full[0]): return None, 0
    ini = pinyin(ch, style=Style.INITIALS, strict=True)[0][0]
    fin = pinyin(ch, style=Style.FINALS, strict=True)[0][0]
    return (ini, fin, full[0][-1]), len(full)


def yue_parts(ch):
    c = ToJyutping.get_jyutping_candidates(ch)
    if not c or not c[0][1]: return None, 0
    m = re.match(r'^(ng|gw|kw|[bpmfdtnlgkhwzcsj])?([a-z]+)([1-6])$', c[0][1][0])
    if not m: return None, 0
    return (m.group(1) or '', m.group(2), m.group(3)), len(c[0][1])


# ---- Korean readings from KRDict words: align hangul syllables with hanja, same length only ----
items = json.load(open(KO, encoding='utf8'))['items']
pos = collections.defaultdict(lambda: [collections.Counter(), collections.Counter()])  # char -> [initial, non-initial]
words = 0
for w, (pron, hanja) in items.items():
    if hanja and HAN.match(hanja) and len(hanja) == len(w) and all('가' <= c <= '힣' for c in w):
        words += 1
        for i, (h, k) in enumerate(zip(hanja, w)):
            pos[h][0 if i == 0 else 1][k] += 1
ko, ko_multi, ko_initial_only, ko_rule = {}, 0, 0, 0
for h, (ini, non) in pos.items():
    base = (non or ini).most_common(1)[0][0]
    ko[h] = base
    if len(set(ini) | set(non)) > 1: ko_multi += 1
    if not non: ko_initial_only += 1
    if non and ini and ini.most_common(1)[0][0] != base: ko_rule += 1

rows, drop_zh, drop_yue, zh_multi, yue_multi = {}, 0, 0, 0, 0
for h, k in ko.items():
    z, nz = zh_parts(h); y, ny = yue_parts(h)
    if z is None: drop_zh += 1
    if y is None: drop_yue += 1
    if z is None or y is None: continue
    rows[h] = {'zh': z, 'yue': y, 'ko': ko_parts(k), 'ko_syll': k, 'n': sum(pos[h][0].values()) + sum(pos[h][1].values())}
    zh_multi += nz > 1; yue_multi += ny > 1
chars = sorted(rows)
NAMES = {'zh': 'Mandarin', 'yue': 'Cantonese', 'ko': 'Korean'}
O += ['# Pilot: predicting a character\'s reading across Mandarin, Cantonese and Korean', '',
      f'- Korean words used (pure hanja, same length as the hangul): {words:,}. Characters with a Korean reading: {len(ko):,}.',
      f'- Dropped for no Mandarin reading: {drop_zh}; no Cantonese reading: {drop_yue}. **Character set for every cell: {len(chars):,}.**',
      f'- Korean: {ko_multi:,} characters show more than one reading in the words; {ko_rule:,} have a different most-common reading '
      f'at the start of a word (initial-sound rule; the non-initial reading is used); {ko_initial_only:,} occur only word-initially.',
      f'- Characters with more than one listed reading: Mandarin {zh_multi / len(chars):.0%}, Cantonese {yue_multi / len(chars):.0%} '
      '(the lists include rare readings). The first listed reading is used.', '']

TARGETS = {'onset': lambda p: p[0], 'rime': lambda p: p[1], 'syllable': lambda p: p[0] + '|' + p[1], 'tone': lambda p: p[2]}
KEYS = {  # backoff chains of source keys, most specific first
    'onset': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[0]],
    'rime': [lambda p: p, lambda p: (p[1], p[2]), lambda p: p[1]],
    'syllable': [lambda p: p, lambda p: (p[0], p[1])],
    'tone': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[2]],
}
MIN = 3


def train(tr, src, tgt, what):
    tabs = [collections.defaultdict(collections.Counter) for _ in KEYS[what]]
    glob = collections.Counter()
    for c in tr:
        t = TARGETS[what](rows[c][tgt]); glob[t] += 1
        for tab, kf in zip(tabs, KEYS[what]): tab[kf(rows[c][src])][t] += 1
    return tabs, glob.most_common(1)[0][0]


def predict(model, p, what, src, tgt, rime_onset=None):
    tabs, g = model
    for tab, kf in zip(tabs, KEYS[what]):
        cnt = tab.get(kf(p))
        if cnt and sum(cnt.values()) >= MIN: return cnt.most_common(1)[0][0]
    return None if what == 'syllable' else g


random.seed(1); order = chars[:]; random.shuffle(order); K = 10
folds = [order[i::K] for i in range(K)]
res = collections.defaultdict(lambda: [0, 0])  # (src, tgt, what) -> [correct, baseline correct]
for f in range(K):
    te = folds[f]; tr = [c for i in range(K) if i != f for c in folds[i]]
    for src in NAMES:
        for tgt in NAMES:
            if src == tgt: continue
            models = {w: train(tr, src, tgt, w) for w in TARGETS}
            for c in te:
                p = rows[c][src]
                for w in TARGETS:
                    if w == 'tone' and tgt == 'ko': continue
                    truth = TARGETS[w](rows[c][tgt]); pr = predict(models[w], p, w, src, tgt)
                    if pr is None:  # whole syllable: back off to predicted onset + predicted rime
                        pr = predict(models['onset'], p, 'onset', src, tgt) + '|' + predict(models['rime'], p, 'rime', src, tgt)
                    res[(src, tgt, w)][0] += pr == truth
                    res[(src, tgt, w)][1] += models[w][1] == truth
N = len(chars)
O += ['## Held-out accuracy (10-fold over characters)', '',
      'Each cell: share of unseen characters whose target reading is guessed right from the source reading. '
      'Baseline = always guessing the target\'s most common value. Compare sources only for the same target.', '',
      '| Target | Source | onset | rime | whole syllable (no tone) | tone |', '|---|---|---|---|---|---|']
for tgt in NAMES:
    b = lambda w: f'{res[(next(s for s in NAMES if s != tgt), tgt, w)][1] / N:.0%}'
    O.append(f'| **{NAMES[tgt]}** | baseline | {b("onset")} | {b("rime")} | {b("syllable")} | {b("tone") if tgt != "ko" else ""} |')
    for src in NAMES:
        if src == tgt: continue
        a = lambda w: f'{res[(src, tgt, w)][0] / N:.0%}'
        O.append(f'| {NAMES[tgt]} | from {NAMES[src]} | {a("onset")} | {a("rime")} | {a("syllable")} | {a("tone") if tgt != "ko" else ""} |')

O += ['', '## Strongest rules per pair (all characters; support = characters with that source value)', '']
for src in NAMES:
    for tgt in NAMES:
        if src == tgt: continue
        O += [f'### {NAMES[src]} → {NAMES[tgt]}', '', '| part | source | target | holds for | characters | examples |', '|---|---|---|---|---|---|']
        cand = []
        for w, i in (('onset', 0), ('rime', 1)):
            tab = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list)
            for c in chars:
                s, t = rows[c][src][i], rows[c][tgt][i]; tab[s][t] += 1; ex[(s, t)].append(c)
            for s, cnt in tab.items():
                t, k = cnt.most_common(1)[0]; n = sum(cnt.values())
                if n >= 40: cand.append((k / n, n, w, s, t, ex[(s, t)]))
        for share, n, w, s, t, e in sorted(cand, reverse=True)[:5] + sorted(cand)[:5]:
            e = sorted(e, key=lambda c: -rows[c]['n'])[:5]
            O.append(f'| {w} | {s or "(none)"} | {t or "(none)"} | {share:.0%} | {n} | {" ".join(e)} |')
        O.append('')
open('PILOT_RESULTS.md', 'w', encoding='utf8').write('\n'.join(O) + '\n')
with open('readings_pilot.csv', 'w', encoding='utf8') as h:
    h.write('char,zh_onset,zh_rime,zh_tone,yue_onset,yue_rime,yue_tone,ko,ko_onset,ko_rime,ko_words\n')
    for c in chars:
        r = rows[c]; h.write(','.join([c, *r['zh'], *r['yue'], r['ko_syll'], r['ko'][0], r['ko'][1], str(r['n'])]) + '\n')
print('\n'.join(O[:22]))
