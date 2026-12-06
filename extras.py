"""Two reviewer checks for the preprint, run on the main set (1,912 characters).
1. Chance-adjusted mutual information between source and target syllable: (I - E) / (H(target) - E), E = mean over shuffles.
2. Accuracy weighted by each character's occurrences in eligible KRDict headwords.
Reuses the definitions of readings.py (its code up to the first evaluation) and writes EXTRAS.md."""
import collections, math, random
src = open('readings.py', encoding='utf8').read()
exec(src[:src.index('P = evaluate(main, pairs=True)')])


def H(counter):
    n = sum(counter.values())
    return -sum(v / n * math.log2(v / n) for v in counter.values())


def cond_H(xs, ys):
    groups = collections.defaultdict(collections.Counter)
    for x, y in zip(xs, ys): groups[x][y] += 1
    return sum(sum(g.values()) / len(xs) * H(g) for g in groups.values())


def adjusted(s, t, chars, n=200):
    """Share of the target's uncertainty the source removes, minus what a source with the same syllable counts
    but no link to the target removes by chance (mean of n shuffles): 0 = no information, 1 = full."""
    xs = [syl(read[c][s]) for c in chars]; ys = [syl(read[c][t]) for c in chars]
    ht = H(collections.Counter(ys)); i = ht - cond_H(xs, ys)
    rnd = random.Random(1); e = 0
    for _ in range(n):
        sh = xs[:]; rnd.shuffle(sh); e += (ht - cond_H(sh, ys)) / n
    return i, e, (i - e) / (ht - e)


E = ['# Extra checks (main set, 1,912 characters)', '',
     '## 1. Information a source gives about the target syllable, adjusted for chance (no model, no tone)', '',
     'Adjusted share = (I - E) / (H(target) - E), where I is the mutual information in bits and E its mean when the source '
     'syllables are shuffled over the characters (200 shuffles). Shuffling keeps each source’s number of distinct syllables, '
     'so sources with many syllables get no credit for it. Shares are of above-chance target uncertainty. Higher = better guide; cells show adjusted share (I, E in bits).', '',
     '| target | H(target) | ' + ' | '.join(f'from {NAMES[s]}' for s in NAMES) + ' |', '|---|---|' + '---|' * len(NAMES)]
for t in NAMES:
    ht = H(collections.Counter(syl(read[c][t]) for c in main)); row = []
    for s in NAMES:
        if s == t: row.append('–'); continue
        i, e, a = adjusted(s, t, main); row.append(f'{a:.2f} ({i:.2f}, {e:.2f})')
    E.append(f'| {NAMES[t]} | {ht:.2f} | ' + ' | '.join(row) + ' |')
E += ['']

wt = {c: sum(pos[c][0].values()) + sum(pos[c][1].values()) for c in main}
P = evaluate(main)
E += ['## 2. Whole-syllable accuracy weighted by KRDict word count (Japanese and Vietnamese use the same Korean counts)', '',
      f'Each character counts once per occurrence in an eligible KRDict headword ({sum(wt.values()):,} occurrences; median {sorted(wt.values())[len(wt) // 2]} per character).', '',
      '| target | source | unweighted | weighted |', '|---|---|---|---|']
for t in ('ko', 'ja', 'vi'):
    for s in ('zh', 'yue'):
        uw = sum(P[(s, t)][c]['syllable'] == syl(read[c][t]) for c in main) / len(main)
        w = sum(wt[c] * (P[(s, t)][c]['syllable'] == syl(read[c][t])) for c in main) / sum(wt.values())
        E.append(f'| {NAMES[t]} | {NAMES[s]} | {uw:.1%} | {w:.1%} |')
open('EXTRAS.md', 'w', encoding='utf8').write('\n'.join(E) + '\n')
print('\n'.join(E))
