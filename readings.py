"""How well does a Chinese character's reading in one language predict its reading in another?
Five languages from one source, the Unicode Han database (Unihan_Readings.txt): Mandarin (kMandarin), Cantonese (kCantonese),
Japanese on'yomi (kJapaneseOn), Korean (kHangul), Vietnamese (kVietnamese). First listed reading per character; for Korean,
the listed reading that KRDict words show when there is one.
Design (fixed in pilot.py before results): one character set for every cell; majority-vote prediction with backoff, a key
used only with 3+ training characters; 10-fold cross-validation over characters; baseline = the target's most common value;
segments and tone scored separately; compare sources only for the same target.
Main set: characters with all five readings that also occur in KRDict Sino-Korean words (a living vocabulary).
Wide set: every character with all five readings.
usage: python -I -X utf8 readings.py      out: RESULTS.md, RULES.md, readings.csv"""
import collections, csv, json, math, random, re, time, unicodedata

UNI = 'data/unihan/Unihan_Readings.txt'
KO = 'C:/Users/mwp5a/claude/yt_lang_ext/ext/data/read_ko.json'
CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
JONG = [''] + list('ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ')
assert len(JONG) == 28
NAMES = {'zh': 'Mandarin', 'yue': 'Cantonese', 'ja': 'Japanese', 'ko': 'Korean', 'vi': 'Vietnamese'}
TONED = {'zh', 'yue', 'vi'}
PY_TONE = {'\u0304': '1', '\u0301': '2', '\u030c': '3', '\u0300': '4'}
VI_TONE = {'\u0300': 'huyen', '\u0301': 'sac', '\u0309': 'hoi', '\u0303': 'nga', '\u0323': 'nang'}
VI_SAME = {'c': 'k', 'q': 'k', 'gh': 'g', 'ngh': 'ng'}  # spelling variants of one sound


def p_zh(v):
    s = unicodedata.normalize('NFD', v.lower()); tone = '5'
    for m, t in PY_TONE.items():
        if m in s: tone = t; s = s.replace(m, '')
    s = unicodedata.normalize('NFC', s)
    m = re.match(r'^(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?([a-zü]+)$', s)
    return (m.group(1) or '', m.group(2), tone) if m else None


def p_yue(v):
    m = re.match(r'^(ng|gw|kw|[bpmfdtnlgkhwzcsj])?([a-z]+)([1-6])$', v)
    return (m.group(1) or '', m.group(2), m.group(3)) if m else None


def p_ja(v):
    m = re.match(r'^(KY|GY|SH|CH|NY|HY|BY|PY|MY|RY|TS|[KGSZJTDNHBPMYRWF])?([AIUEO][A-Z]*)$', v)
    return (m.group(1) or '', m.group(2), '') if m else None


def p_ko(v):
    s = v.split(':')[0]
    if len(s) != 1 or not '가' <= s <= '힣': return None
    n = ord(s) - 0xAC00
    return (CHO[n // 588], JUNG[(n % 588) // 28] + JONG[n % 28], '')


def p_vi(v):
    s = unicodedata.normalize('NFD', v.lower()); tone = 'ngang'
    for m, t in VI_TONE.items():
        if m in s: tone = t; s = s.replace(m, '')
    s = unicodedata.normalize('NFC', s)
    m = re.match(r'^(ngh|ng|nh|gh|gi|kh|ph|th|tr|ch|qu|[bcdđghklmnpqrstvx])?(\w+)$', s)
    if not m: return None
    if not m.group(2) or not re.search(r'[aăâeêioôơuưy]', m.group(2)):  # "gi" + nothing, e.g. "gì"
        m = re.match(r'^(g|[bcdđhklmnpqrstvx])?(\w+)$', s)
    o = m.group(1) or ''
    return (VI_SAME.get(o, o), m.group(2), tone)


assert p_ko('경:0E') == ('ㄱ', 'ㅕㅇ', '') and p_ko('일') == ('ㅇ', 'ㅣㄹ', '') and p_vi('nghĩa') == ('ng', 'ia', 'nga')
FIELD = {'kMandarin': ('zh', p_zh), 'kCantonese': ('yue', p_yue), 'kJapaneseOn': ('ja', p_ja), 'kHangul': ('ko', p_ko), 'kVietnamese': ('vi', p_vi)}
read = collections.defaultdict(dict); allr = collections.defaultdict(dict); raw = collections.Counter(); bad = collections.Counter()
for ln in open(UNI, encoding='utf8'):
    if not ln.startswith('U+'): continue
    cp, f, v = ln.rstrip('\n').split('\t', 2)
    if f in FIELD:
        lang, fn = FIELD[f]; raw[lang] += 1; ps = [p for p in map(fn, v.split()) if p]
        if not ps: bad[lang] += 1; continue
        ch = chr(int(cp[2:], 16)); read[ch][lang] = ps[0]; allr[ch][lang] = ps

# characters used in KRDict Sino-Korean words, with the reading the words show (pilot.py logic)
items = json.load(open(KO, encoding='utf8'))['items']; HAN = re.compile(r'^[\u3400-\u9fff\uf900-\ufaff]+$')
pos = collections.defaultdict(lambda: [collections.Counter(), collections.Counter()])
for w, (pron, hanja) in items.items():
    if hanja and HAN.match(hanja) and len(hanja) == len(w) and all('가' <= c <= '힣' for c in w):
        for i, (h, k) in enumerate(zip(hanja, w)): pos[h][0 if i == 0 else 1][k] += 1
krdict = {h: (non or ini).most_common(1)[0][0] for h, (ini, non) in pos.items()}
first_ok = swapped = 0
for c, k in krdict.items():
    if 'ko' in read[c]:
        kp = p_ko(k)
        if kp == read[c]['ko']: first_ok += 1
        elif kp in allr[c]['ko']: read[c]['ko'] = kp; swapped += 1

has = lambda c, langs: all(l in read[c] for l in langs)
wide = sorted(c for c in list(read) if has(c, NAMES))
main = [c for c in wide if c in krdict]
L4 = [l for l in NAMES if l != 'vi']
main4 = sorted(c for c in list(read) if has(c, L4) and c in krdict)
single_ja = [c for c in main if len(allr[c]['ja']) == 1]
syl = lambda p: p[0] + '|' + p[1]
nko = sum(1 for c in krdict if 'ko' in read[c])
O = ["# Predicting a character's reading across five languages", '',
     '**Pilot.** The question: if you know how a character is read in one language, how often can you guess its reading in another?', '',
     'Closest earlier work: Nguyen, Ngo and Chen (2018, EMNLP, arXiv 1809.04203) predict Cantonese readings with a neural network from '
     'the character shape plus its Mandarin, Korean and Vietnamese readings, on the same Unihan data. This file adds what that paper '
     'does not have: every language pair on one character set, Japanese, readable rules (RULES.md) and a learner framing. '
     'It is not the first measurement of such predictability. Work written in Chinese, Korean or Japanese has not been searched.', '',
     'Source: Unicode Han database (Unihan_Readings.txt, Unicode 18.0). One reading per character: the first one listed.', '',
     '| Language | characters with a reading | could not be parsed | main set: more than one listed reading | main set: different syllables (no tone) |', '|---|---|---|---|---|']
for l in NAMES:
    O.append(f'| {NAMES[l]} | {raw[l]:,} | {bad[l]:,} | {sum(1 for c in main if len(allr[c][l]) > 1) / len(main):.0%} | {len({syl(read[c][l]) for c in main})} |')
O += ['', f'- Characters with all five readings (wide set): **{len(wide):,}**.',
      f'- Of those, used in KRDict Sino-Korean words (main set): **{len(main):,}**.',
      f'- Korean: of {nko:,} KRDict characters with a Unihan reading, the first listed reading is the one the KRDict words show for '
      f'{first_ok / nko:.1%}; for {swapped} more a later listed reading is, and that one is used.']
try:
    pil = [r['char'] for r in csv.DictReader(open('readings_pilot.csv', encoding='utf8'))]
    O.append(f'- Of the {len(pil):,} characters in the three-language pilot, no reading in the field: '
             + ', '.join(f'{NAMES[l]} {sum(1 for c in pil if l not in read[c]):,}' for l in NAMES)
             + f'. Without Vietnamese the set is {len(main4):,} characters (four-language table below).')
except FileNotFoundError:
    pass
O += ['', 'Accuracy can be compared between sources for one target. It cannot be compared between targets, because a language with '
      'fewer different syllables is easier to guess.', '']


PARTS = ('onset', 'rime', 'syllable', 'tone')
TARGETS = {'onset': lambda p: p[0], 'rime': lambda p: p[1], 'syllable': syl, 'tone': lambda p: p[2]}
KEYS = {'onset': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[0]],
        'rime': [lambda p: p, lambda p: (p[1], p[2]), lambda p: p[1]],
        'syllable': [lambda p: p, lambda p: (p[0], p[1])],
        'tone': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[2]]}
JOINT = {'onset': lambda a, b: (a[0], b[0]), 'rime': lambda a, b: (a[1], b[1]),
         'syllable': lambda a, b: (a[0], a[1], b[0], b[1]), 'tone': lambda a, b: (a[2], b[2])}
MIN, K = 3, 10
name = lambda s: NAMES[s] if isinstance(s, str) else ' + '.join(NAMES[x] for x in s)


def train(tr, src, tgt, what):
    tabs = [collections.defaultdict(collections.Counter) for _ in KEYS[what]]; glob = collections.Counter()
    for c in tr:
        t = TARGETS[what](read[c][tgt]); glob[t] += 1
        for tab, kf in zip(tabs, KEYS[what]): tab[kf(read[c][src])][t] += 1
    return tabs, glob.most_common(1)[0][0]


def predict(model, p, what):  # -> (value, share of training characters with that key that have the value)
    tabs, g = model
    for tab, kf in zip(tabs, KEYS[what]):
        cnt = tab.get(kf(p))
        if cnt and sum(cnt.values()) >= MIN:
            v, k = cnt.most_common(1)[0]; return v, k / sum(cnt.values())
    return (None, 0) if what == 'syllable' else (g, 0)


def guess(models, p):  # one source: all four parts; whole syllable backs off to guessed onset + guessed rime
    g = {w: predict(models[w], p, w) for w in PARTS}
    if g['syllable'][0] is None: g['syllable'] = (g['onset'][0] + '|' + g['rime'][0], g['onset'][1] * g['rime'][1])
    return g


def folds_of(chars, seed):
    random.seed(seed); order = chars[:]; random.shuffle(order)
    return [order[i::K] for i in range(K)]


def evaluate(chars, langs=NAMES, seed=1, pairs=False):
    """pred[(source, target)][char] = {part: guessed value}; source 'base' = most common value; a tuple = two sources.
    Two sources: the value most often seen with the pair of source values (3+ training characters), else the more
    confident of the two one-source guesses. Whole syllable: joint key, else two-source onset + two-source rime."""
    pred = collections.defaultdict(dict)
    for f, te in enumerate(F := folds_of(chars, seed)):
        tr = [c for i in range(K) if i != f for c in F[i]]
        for tgt in langs:
            srcs = [s for s in langs if s != tgt]
            M = {s: {w: train(tr, s, tgt, w) for w in PARTS} for s in srcs}
            for c in te:
                pred[('base', tgt)][c] = {w: M[srcs[0]][w][1] for w in PARTS}
                G = {s: guess(M[s], read[c][s]) for s in srcs}
                for s in srcs: pred[(s, tgt)][c] = {w: G[s][w][0] for w in PARTS}
                pred[('_conf', tgt)][c] = G
            if not pairs: continue
            for i, a in enumerate(srcs):
                for b in srcs[i + 1:]:
                    J = {w: collections.defaultdict(collections.Counter) for w in PARTS}
                    for c in tr:
                        for w in PARTS: J[w][JOINT[w](read[c][a], read[c][b])][TARGETS[w](read[c][tgt])] += 1
                    for c in te:
                        G = pred[('_conf', tgt)][c]; out = {}
                        for w in ('onset', 'rime', 'tone', 'syllable'):
                            cnt = J[w].get(JOINT[w](read[c][a], read[c][b]))
                            if cnt and sum(cnt.values()) >= MIN: out[w] = cnt.most_common(1)[0][0]
                            elif w == 'syllable': out[w] = out['onset'] + '|' + out['rime']
                            else: out[w] = (G[a] if G[a][w][1] >= G[b][w][1] else G[b])[w][0]
                        pred[((a, b), tgt)][c] = out
    return pred


def acc(pred, src, tgt, w, chars):
    if w == 'any': return sum(pred[(src, tgt)][c]['syllable'] in {syl(q) for q in allr[c][tgt]} for c in chars) / len(chars)
    return sum(pred[(src, tgt)][c][w] == TARGETS[w](read[c][tgt]) for c in chars) / len(chars)


def paired(pred, a, b, tgt, chars, w='syllable'):  # characters only a gets right, only b gets right, two-sided sign test
    ra = [pred[(a, tgt)][c][w] == TARGETS[w](read[c][tgt]) for c in chars]
    rb = [pred[(b, tgt)][c][w] == TARGETS[w](read[c][tgt]) for c in chars]
    x = sum(p and not q for p, q in zip(ra, rb)); y = sum(q and not p for p, q in zip(ra, rb)); n = x + y
    p = min(1, 2 * sum(math.comb(n, i) for i in range(min(x, y) + 1)) / 2 ** n) if n else 1
    return x, y, p


pv = lambda p: '<0.001' if p < 0.001 else f'{p:.3f}'


def matrix(pred, chars, langs, w='syllable'):
    out = ['| from \\ to | ' + ' | '.join(NAMES[l] for l in langs) + ' |', '|---|' + '---|' * len(langs)]
    for src in langs:
        out.append(f'| {NAMES[src]} | ' + ' | '.join('' if src == t else f'{acc(pred, src, t, w, chars):.0%}' for t in langs) + ' |')
    return out + ['']


def table(chars, title, pred):
    out = [f'## {title} ({len(chars):,} characters, 10-fold held-out)', '',
           'Share of unseen characters whose target reading is guessed right from the source reading. Baseline = always the '
           'target\'s most common value. "Any reading" counts a guess as right when it equals any reading listed for the character.', '',
           '| Target | Source | onset | rime | whole syllable (no tone) | any reading | tone |', '|---|---|---|---|---|---|---|']
    for tgt in NAMES:
        a = lambda s, w: f'{acc(pred, s, tgt, w, chars):.0%}'; tone = lambda s: a(s, 'tone') if tgt in TONED else ''
        out.append(f'| **{NAMES[tgt]}** | baseline | {a("base", "onset")} | {a("base", "rime")} | {a("base", "syllable")} | | {tone("base")} |')
        for src in sorted((s for s in NAMES if s != tgt), key=lambda s: -acc(pred, s, tgt, 'syllable', chars)):
            out.append(f'| {NAMES[tgt]} | from {NAMES[src]} | {a(src, "onset")} | {a(src, "rime")} | {a(src, "syllable")} | {a(src, "any")} | {tone(src)} |')
    return out + ['', '**Whole-syllable accuracy, source in rows, target in columns**', ''] + matrix(pred, chars, NAMES)


T0 = time.time()
P = evaluate(main, pairs=True)
O += table(main, 'Main set: characters in living Sino-Korean vocabulary', P)
stab = [evaluate(main, seed=s) for s in (2, 3)]
spread = max(abs(acc(r, s, t, 'syllable', main) - acc(P, s, t, 'syllable', main)) for r in stab for s in NAMES for t in NAMES if s != t)
O += [f'Stability: with two other random splits of the main set, no whole-syllable cell moves by more than {spread:.1%}.', '']

# ---- which source is better, on the same characters ----
O += ['### Is the best source really better than the next one? (main set, whole syllable)', '',
      'Counted on the same held-out characters: how many only the first source gets right, how many only the second. '
      'The p value is a two-sided sign test on those two counts, for one split. Another split moves a cell by up to 3 points, '
      'so read p between 0.01 and 0.1 as no finding.', '',
      '| Target | 1st source | 2nd source | only 1st right | only 2nd right | p | 2nd | 3rd | only 2nd right | only 3rd right | p |', '|---|---|---|---|---|---|---|---|---|---|---|']
for tgt in NAMES:
    r = sorted((s for s in NAMES if s != tgt), key=lambda s: -acc(P, s, tgt, 'syllable', main))
    x, y, p = paired(P, r[0], r[1], tgt, main); x2, y2, p2 = paired(P, r[1], r[2], tgt, main)
    O.append(f'| {NAMES[tgt]} | {NAMES[r[0]]} | {NAMES[r[1]]} | {x} | {y} | {pv(p)} | {NAMES[r[1]]} | {NAMES[r[2]]} | {x2} | {y2} | {pv(p2)} |')
O += ['', '| Question | only first right | only second right | p |', '|---|---|---|---|']
for a, b, tgt in (('yue', 'zh', 'ko'), ('yue', 'zh', 'ja'), ('yue', 'zh', 'vi'), ('ko', 'ja', 'zh'), ('ko', 'ja', 'yue')):
    x, y, p = paired(P, a, b, tgt, main)
    O.append(f'| Guessing {NAMES[tgt]}: {NAMES[a]} against {NAMES[b]} | {x} | {y} | {pv(p)} |')
O.append('')

# ---- two sources ----
O += ['## Knowing two languages (main set, whole syllable)', '',
      'The guess uses the pair of source values when 3 or more training characters share it, and otherwise the more confident '
      'of the two one-language guesses. Gain = two languages against the better one alone, on the same characters. '
      'Part of a small gain can come from the lookup being weak with one source. The Korean table further down repeats the '
      'comparison with the second model, and only gains that show there too should be trusted.', '',
      '| Target | two sources | accuracy | better one alone | accuracy | only the pair right | only the single right | p |', '|---|---|---|---|---|---|---|---|']
for tgt in NAMES:
    srcs = [s for s in NAMES if s != tgt]
    for ab in sorted(((a, b) for i, a in enumerate(srcs) for b in srcs[i + 1:]), key=lambda ab: -acc(P, ab, tgt, 'syllable', main)):
        best = max(ab, key=lambda s: acc(P, s, tgt, 'syllable', main)); x, y, p = paired(P, ab, best, tgt, main)
        O.append(f'| {NAMES[tgt]} | {name(ab)} | {acc(P, ab, tgt, "syllable", main):.0%} | {NAMES[best]} | {acc(P, best, tgt, "syllable", main):.0%} | {x} | {y} | {pv(p)} |')
O.append('')
# ---- where the Cantonese advantage comes from ----
grp = lambda c: 'ends in p, t or k' if read[c]['yue'][1][-1] in 'ptk' else 'ends in m' if read[c]['yue'][1][-1] == 'm' else 'all other'
O += ['## Where the Cantonese advantage comes from (main set)', '',
      'Characters grouped by the end of their Cantonese syllable. Mandarin lost the final p, t, k and merged final m into n. '
      'Cantonese, Korean and Japanese each kept a trace of them.', '',
      '| Cantonese syllable | characters | target | rime right: from Mandarin | from Cantonese | onset right: from Mandarin | from Cantonese | whole syllable: from Mandarin | from Cantonese |', '|---|---|---|---|---|---|---|---|---|']
for g in ('ends in p, t or k', 'ends in m', 'all other'):
    cs = [c for c in main if grp(c) == g]
    for tgt in ('ko', 'ja'):
        O.append(f'| {g} | {len(cs)} | {NAMES[tgt]} | ' + ' | '.join(f'{acc(P, s, tgt, w, cs):.0%}' for w in ('rime', 'onset', 'syllable') for s in ('zh', 'yue')) + ' |')
O.append('')
print(f'lookup done {time.time() - T0:.0f}s', flush=True)

# ---- second predictor, fixed before looking: logistic regression on the same folds ----
try:
    import warnings
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.linear_model import LogisticRegression
    warnings.filterwarnings('ignore'); HAVE_LR = True
except ImportError:
    HAVE_LR = False
F1 = lambda p, x='': {x + 'o': p[0], x + 'r': p[1], x + 't': p[2], x + 'or': p[0] + '|' + p[1], x + 'ot': p[0] + '|' + p[2], x + 'rt': p[1] + '|' + p[2], x + 'ort': '|'.join(p)}


def feat(c, src):  # two sources: the features of both, each marked with its language
    if isinstance(src, str): return F1(read[c][src])
    d = {}
    for s in src: d.update(F1(read[c][s], s + ':'))
    return d


def lr_eval(chars, srcs, tgts, seed=1):
    out = collections.defaultdict(dict)
    for f, te in enumerate(F := folds_of(chars, seed)):
        tr = [c for i in range(K) if i != f for c in F[i]]
        for src in srcs:
            dv = DictVectorizer(); Xtr = dv.fit_transform([feat(c, src) for c in tr]); Xte = dv.transform([feat(c, src) for c in te])
            for tgt in tgts:
                if tgt == src or tgt in src: continue
                g = {}
                for w in ('onset', 'rime'):
                    g[w] = LogisticRegression(C=10, max_iter=300).fit(Xtr, [TARGETS[w](read[c][tgt]) for c in tr]).predict(Xte)
                for i, c in enumerate(te): out[(src, tgt)][c] = {'onset': g['onset'][i], 'rime': g['rime'][i], 'syllable': g['onset'][i] + '|' + g['rime'][i]}
        print(f'  logistic fold {f + 1}/{K} {time.time() - T0:.0f}s', flush=True)
    return out


if HAVE_LR:
    LR = lr_eval(main, list(NAMES), list(NAMES))
    O += ['## Check with a second model (main set, whole syllable)', '',
          'Logistic regression on the source onset, rime, tone and their combinations, chosen before looking, same folds. '
          'It guesses onset and rime separately. The question is only whether the order of sources stays the same.', '',
          'It does where the gap is large: Cantonese stays about 10 points ahead of Mandarin for guessing Korean and Japanese, and '
          'Japanese stays last. The top places for the Cantonese, Japanese and Korean targets are ties and change order between the '
          'two models. Vietnamese as a source gains 6 to 10 points under this model and the other sources 1 to 5, so the simple lookup '
          'undersells a source with many different syllables. The lookup\'s "Cantonese ahead of Vietnamese for guessing Mandarin" '
          '(p<0.001 above) shrinks to 59% against 56% here and is not a finding.', ''] + matrix(LR, main, NAMES)
    O += ['| Target | order of sources, lookup | order of sources, logistic regression |', '|---|---|---|']
    for tgt in NAMES:
        o = lambda pr: ' > '.join(f'{NAMES[s]} {acc(pr, s, tgt, "syllable", main):.0%}' for s in sorted((s for s in NAMES if s != tgt), key=lambda s: -acc(pr, s, tgt, 'syllable', main)))
        O.append(f'| {NAMES[tgt]} | {o(P)} | {o(LR)} |')
    O.append('')
else:
    O += ['## Check with a second model', '', 'scikit-learn is not installed, so this check did not run.', '']

O += table(wide, 'Wide set: every character with all five readings', evaluate(wide))
O += [f'## Check on Japanese: main-set characters with one listed on\'yomi only ({len(single_ja):,} characters)', '',
      'If Japanese is a weak source only because the wrong one of several readings was picked, it should catch up here.', '']
O += matrix(evaluate(single_ja), single_ja, NAMES)
P4 = evaluate(main4, L4, pairs=True)
O += [f'## Four languages, without Vietnamese ({len(main4):,} characters in KRDict words)', ''] + matrix(P4, main4, L4)

# ---- Korean words: can a whole Sino-Korean word be read off its characters? ----
set4 = set(main4); words = []
for w, (pron, hanja) in items.items():
    if hanja and HAN.match(hanja) and len(hanja) == len(w) and all('가' <= c <= '힣' for c in w): words.append((w, hanja))
cov = [(w, h) for w, h in words if all(c in set4 for c in h)]
slots = [(i, p_ko(k), c) for w, h in cov for i, (c, k) in enumerate(zip(h, w))]
diff0 = sum(k != read[c]['ko'] for i, k, c in slots if i == 0) / sum(i == 0 for i, k, c in slots)
diff1 = sum(k != read[c]['ko'] for i, k, c in slots if i > 0) / sum(i > 0 for i, k, c in slots)
O += ['## Korean words', '',
      f'KRDict words written fully in characters, one hangul syllable per character: {len(words):,}. Words whose characters are all in the '
      f'four-language set: {len(cov):,} ({len(cov) / len(words):.0%}); {sum(len(h) == 2 for w, h in cov):,} of them have two characters.', '',
      f'The written syllable differs from the character\'s usual reading in {diff0:.1%} of first syllables (initial-sound rule and '
      f'other variant readings) and {diff1:.1%} of later syllables. "As written" scores against the spelling of the word, so that share '
      'is lost for every source. "Usual reading" scores against the usual reading of each character.', '',
      'Characters are held out, words are not: a word counts as right when every one of its characters was guessed right while that '
      'character was unseen. These are dictionary words, each counted once, not words weighted by how often they are used.', '',
      'Lookup figures are for three random splits (lowest to highest). The logistic regression is the second model, one split.', '',
      '| Source known | characters right: lookup | characters right: logistic | whole word right: lookup | whole word right: logistic | whole word as written: lookup |', '|---|---|---|---|---|---|']
srcs = ['yue', 'zh', 'ja']; srcs += [(a, b) for i, a in enumerate(L4) for b in L4[i + 1:] if 'ko' not in (a, b)]
runs = [P4] + [evaluate(main4, L4, seed=s, pairs=True) for s in (2, 3)]
LR4 = lr_eval(main4, srcs, ['ko']) if HAVE_LR else None
wordok = lambda pr, s, strict=False: sum(all(pr[(s, 'ko')][c]['syllable'] == syl(p_ko(k) if strict else read[c]['ko']) for c, k in zip(h, w)) for w, h in cov) / len(cov)
rng = lambda v: f'{min(v):.0%}' if round(min(v), 2) == round(max(v), 2) else f'{min(v):.0%} to {max(v):.0%}'
for s in ['base'] + sorted(srcs, key=lambda s: -acc(P4, s, 'ko', 'syllable', main4)):
    ca = rng([acc(r, s, 'ko', 'syllable', main4) for r in runs]); wu = rng([wordok(r, s) for r in runs]); ww = rng([wordok(r, s, True) for r in runs])
    lc = f'{acc(LR4, s, "ko", "syllable", main4):.0%}' if LR4 and s != 'base' else ''; lw = f'{wordok(LR4, s):.0%}' if LR4 and s != 'base' else ''
    O.append(f'| {"blind guess" if s == "base" else name(s)} | {ca} | {lc} | {wu} | {lw} | {ww} |')
if LR4:
    O += ['', 'Second language against the better single language, both with logistic regression, same characters:', '',
          '| two sources | better one alone | only the pair right | only the single right | p |', '|---|---|---|---|---|']
    for ab in [s for s in srcs if not isinstance(s, str)]:
        best = max(ab, key=lambda s: acc(LR4, s, 'ko', 'syllable', main4)); x, y, p = paired(LR4, ab, best, 'ko', main4)
        O.append(f'| {name(ab)} {acc(LR4, ab, "ko", "syllable", main4):.0%} | {NAMES[best]} {acc(LR4, best, "ko", "syllable", main4):.0%} | {x} | {y} | {pv(p)} |')
O += ['', '## Limits', '',
      '- One reading per character. Japanese lists several on\'yomi for 45% of the main set and the listed order is mixed.',
      '- The Vietnamese field mixes Sino-Vietnamese readings with native (Nôm) readings and was not separated. Every Vietnamese cell is provisional and no claim rests on it.',
      '- Units are spelling units of each romanisation (for example pinyin y and w count as onsets).',
      '- The lookup is deliberately simple. The logistic regression shows how much a different model changes the picture.',
      '- Korean words only. Japanese compounds change their readings inside a word (doubling, voicing), which is a separate question.', '']

# ---- harder split: whole phonetic families held out together (Unihan kPhonetic, Casey's classes) ----
fam = {}; multi = set()
for ln in open('data/unihan/Unihan_DictionaryLikeData.txt', encoding='utf8'):
    if '\tkPhonetic\t' in ln:
        cp, _, v = ln.rstrip('\n').split('\t'); fam[chr(int(cp[2:], 16))] = re.sub(r'[^0-9]', '', v.split()[0]); multi.add(chr(int(cp[2:], 16))) if len(v.split()) > 1 else None
_folds_random = folds_of
def folds_of(chars, seed):
    random.seed(seed); groups = collections.defaultdict(list)
    for c in chars: groups[fam.get(c, 'solo' + c)].append(c)
    keys = sorted(groups); random.shuffle(keys); F = [[] for _ in range(K)]
    for k in sorted(keys, key=lambda k: -len(groups[k])): min(F, key=len).extend(groups[k])
    return F
nfam = len({fam[c] for c in main if c in fam}); nin = sum(c in fam for c in main)
PF = evaluate(main)
folds_of = _folds_random
O += ['## Harder split: phonetic families held out together (main set, whole syllable)', '',
      'Characters that share a phonetic component often share a reading. Here every character of one phonetic family (Unihan kPhonetic) '
      f'is in the same fold, so the test characters come from families never seen in training. {nin:,} of {len(main):,} characters have a family '
      f'({nfam:,} families); the rest are their own group.', '',
      '| from \\ to | ' + ' | '.join(NAMES.values()) + ' |', '|---' * (len(NAMES) + 1) + '|']
for s_ in NAMES:
    O.append(f'| {NAMES[s_]} | ' + ' | '.join('' if s_ == t else f'{acc(PF, s_, t, "syllable", main):.0%}' for t in NAMES) + ' |')
O += ['', '| Question | random split | family split | only first right | only second right | p |', '|---|---|---|---|---|---|']
for t, a_, b_ in (('ko', 'yue', 'zh'), ('ja', 'yue', 'zh'), ('vi', 'yue', 'zh')):
    x, y, pv_ = paired(PF, a_, b_, t, main)
    O.append(f'| Guessing {NAMES[t]}: {NAMES[a_]} against {NAMES[b_]} | {acc(P, a_, t, "syllable", main):.0%} vs {acc(P, b_, t, "syllable", main):.0%} '
             f'| {acc(PF, a_, t, "syllable", main):.0%} vs {acc(PF, b_, t, "syllable", main):.0%} | {x} | {y} | {pv(pv_)} |')
O.append('')

# ---- family-level uncertainty and coda-group summary (numbers quoted in the paper) ----
def right(pred, s_, t, c): return pred[(s_, t)][c]['syllable'] == syl(read[c][t])
groups = collections.defaultdict(list)
for c in main: groups[fam.get(c, 'solo' + c)].append(c)
G = list(groups.values()); random.seed(7)
O += ['## Family-level check (main set, phonetic families held out)', '',
      'Characters in one phonetic family are not independent. Here the difference between Cantonese and Mandarin as sources is '
      'resampled by family (2,000 bootstrap draws over the families), and a sign test is run over families instead of characters.', '',
      '| Target | Cantonese minus Mandarin | 95% interval (families resampled) | families Cantonese better | families Mandarin better | p |', '|---|---|---|---|---|---|']
for t in ('ko', 'ja'):
    d = [(sum(right(PF, 'yue', t, c) - right(PF, 'zh', t, c) for c in g), len(g)) for g in G]
    est = sum(x for x, _ in d) / len(main); bs = []
    for _ in range(2000):
        smp = [d[random.randrange(len(d))] for _ in d]; bs.append(sum(x for x, _ in smp) / sum(n for _, n in smp))
    bs.sort(); a_ = sum(1 for x, _ in d if x > 0); b_ = sum(1 for x, _ in d if x < 0); n_ = a_ + b_
    p_ = min(1, 2 * sum(math.comb(n_, i) for i in range(min(a_, b_) + 1)) / 2 ** n_)
    O.append(f'| {NAMES[t]} | {est * 100:.1f} points | {bs[49] * 100:.1f} to {bs[1949] * 100:.1f} | {a_} | {b_} | {pv(p_)} |')
O += ['', '## Coda groups combined (main set, random split, whole syllable)', '',
      '| Target | group | characters | from Mandarin | from Cantonese | Cantonese minus Mandarin (points) | share of the net advantage |', '|---|---|---|---|---|---|---|']
for t in ('ko', 'ja'):
    tot = sum(right(P, 'yue', t, c) - right(P, 'zh', t, c) for c in main)
    for gname, test in (('-p, -t, -k or -m', lambda r: r[-1:] in ('p', 't', 'k', 'm')), ('other', lambda r: r[-1:] not in ('p', 't', 'k', 'm'))):
        cs = [c for c in main if test(read[c]['yue'][1])]
        y_ = sum(right(P, 'yue', t, c) for c in cs); z_ = sum(right(P, 'zh', t, c) for c in cs)
        O.append(f'| {NAMES[t]} | {gname} | {len(cs)} | {z_ / len(cs):.1%} | {y_ / len(cs):.1%} | {(y_ - z_) / len(cs) * 100:.1f} | {(y_ - z_) / tot:.0%} |')
O += ['', f'Gap for Korean, random split: {(acc(P, "yue", "ko", "syllable", main) - acc(P, "zh", "ko", "syllable", main)) * 100:.1f} points; '
      f'family split: {(acc(PF, "yue", "ko", "syllable", main) - acc(PF, "zh", "ko", "syllable", main)) * 100:.1f}. '
      f'Main-set characters listing more than one kPhonetic class: {sum(1 for c in main if c in multi)}.', '']
open('RESULTS.md', 'w', encoding='utf8').write('\n'.join(O) + '\n')

# ---- RULES.md: the correspondences themselves ----
wcount = {c: sum(pos[c][0].values()) + sum(pos[c][1].values()) for c in main}
R = ['# Reading rules between each pair of languages', '',
     f'Main set, {len(main):,} characters. A rule says: characters with this onset (or rime) in the source language most often have '
     'that onset (or rime) in the target. The rules here are counted on all characters. RESULTS.md gives the score of the same kind '
     'of lookup on characters it has not seen. Per pair: the ten onset rules and ten rime rules that cover the most characters. '
     'Examples are the characters used in the most Korean words. Vietnamese rules are provisional.', '']
for src in NAMES:
    for tgt in NAMES:
        if src == tgt: continue
        R += [f'## {NAMES[src]} → {NAMES[tgt]}', '']
        for w, i in (('onset', 0), ('rime', 1)):
            tab = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list)
            for c in main: s, t = read[c][src][i], read[c][tgt][i]; tab[s][t] += 1; ex[(s, t)].append(c)
            hit = sum(cnt.most_common(1)[0][1] for cnt in tab.values())
            R += [f'**{w}**: {len(tab)} source values; following the most common rule for each gets {hit / len(main):.0%} of characters right.', '',
                  f'| {NAMES[src]} {w} | {NAMES[tgt]} {w} | holds for | characters | examples | next most common |', '|---|---|---|---|---|---|']
            for s, cnt in sorted(tab.items(), key=lambda kv: -sum(kv[1].values()))[:10]:
                (t, k), n = cnt.most_common(1)[0], sum(cnt.values()); e = ' '.join(sorted(ex[(s, t)], key=lambda c: -wcount[c])[:5])
                nx = ', '.join(f'{t2 or "(none)"} {k2 / n:.0%}' for t2, k2 in cnt.most_common(3)[1:])
                R.append(f'| {s or "(none)"} | {t or "(none)"} | {k / n:.0%} | {n} | {e} | {nx} |')
            R.append('')
open('RULES.md', 'w', encoding='utf8').write('\n'.join(R) + '\n')
with open('readings.csv', 'w', encoding='utf8') as h:
    h.write('char,in_main,' + ','.join(f'{l}_{x}' for l in NAMES for x in ('onset', 'rime', 'tone')) + '\n')
    for c in wide: h.write(','.join([c, str(int(c in krdict))] + [x for l in NAMES for x in read[c][l]]) + '\n')
print(f'done {time.time() - T0:.0f}s')
