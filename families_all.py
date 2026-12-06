"""Stricter family split for the reviewer: characters linked by ANY listed kPhonetic class (connected components over
all classes, not just the first) are kept in one fold. Also evaluates Mandarin + Cantonese together under that split.
Writes FAMILIES_ALL.md."""
import collections, re, random
src = open('readings.py', encoding='utf8').read()
exec(src[:src.index('P = evaluate(main, pairs=True)')])
cls = {}
for ln in open('data/unihan/Unihan_DictionaryLikeData.txt', encoding='utf8'):
    if '\tkPhonetic\t' in ln:
        cp, _, v = ln.rstrip('\n').split('\t'); cls[chr(int(cp[2:], 16))] = {re.sub(r'[^0-9]', '', x) for x in v.split()}
parent = {}
def find(x):
    while parent.setdefault(x, x) != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
for c in main:
    for k in cls.get(c, ()): parent[find('c' + c)] = find('k' + k)
root = {c: find('c' + c) for c in main}
first = {}
for c in sorted(main): first.setdefault(root[c], c)
comp = {c: first[root[c]] for c in main}  # name each group by its first character, so folds do not depend on hash order
sizes = sorted(collections.Counter(comp.values()).values(), reverse=True)
def folds_of(chars, seed):
    random.seed(seed); groups = collections.defaultdict(list)
    for c in chars: groups[comp[c]].append(c)
    keys = sorted(groups); random.shuffle(keys); F = [[] for _ in range(K)]
    for k in sorted(keys, key=lambda k: -len(groups[k])): min(F, key=len).extend(groups[k])
    return F
F = folds_of(main, 1); fold = {c: i for i, f in enumerate(F) for c in f}
leak = sum(any(fold[d] != fold[c] for d in main if cls.get(d, set()) & cls.get(c, set())) for c in main)
PA = evaluate(main, pairs=True)
a, b = src.index('# ---- second predictor'), src.index('if HAVE_LR:' + chr(10) + '    LR = lr_eval')
import time; T0 = time.time(); exec(src[a:b])
LRA = lr_eval(main, ['zh', 'yue'], ['ko', 'ja', 'vi'])
L = ['# Stricter family split: all listed phonetic classes (main set, 1,912 characters)', '',
     f'Characters linked through any listed kPhonetic class form one group ({len(sizes):,} groups; largest {sizes[0]}, then {sizes[1]}, {sizes[2]}). '
     f'Test characters sharing any class with a training character: {leak}.', '',
     '| target | Mandarin | Cantonese | Mandarin + Cantonese | only Cantonese right | only Mandarin right | p | logistic: Mandarin | logistic: Cantonese |', '|---|---|---|---|---|---|---|---|---|']
for t in ('ko', 'ja', 'vi'):
    x, y, p_ = paired(PA, 'yue', 'zh', t, main)
    both = acc(PA, ('zh', 'yue') if ('zh', 'yue') in [k[0] for k in PA] else ('yue', 'zh'), t, 'syllable', main)
    L.append(f"| {NAMES[t]} | {acc(PA, 'zh', t, 'syllable', main):.1%} | {acc(PA, 'yue', t, 'syllable', main):.1%} | {both:.1%} | {x} | {y} | {pv(p_)} | {acc(LRA, 'zh', t, 'syllable', main):.1%} | {acc(LRA, 'yue', t, 'syllable', main):.1%} |")
open('FAMILIES_ALL.md', 'w', encoding='utf8').write('\n'.join(L) + '\n'); print('\n'.join(L))
