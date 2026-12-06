# Predicting a character's reading across five languages

**Pilot.** The question: if you know how a character is read in one language, how often can you guess its reading in another?

Closest earlier work: Nguyen, Ngo and Chen (2018, EMNLP, arXiv 1809.04203) predict Cantonese readings with a neural network from the character shape plus its Mandarin, Korean and Vietnamese readings, on the same Unihan data. This file adds what that paper does not have: every language pair on one character set, Japanese, readable rules (RULES.md) and a learner framing. It is not the first measurement of such predictability. Work written in Chinese, Korean or Japanese has not been searched.

Source: Unicode Han database (Unihan_Readings.txt, Unicode 18.0). One reading per character: the first one listed.

| Language | characters with a reading | could not be parsed | main set: more than one listed reading | main set: different syllables (no tone) |
|---|---|---|---|---|
| Mandarin | 44,355 | 0 | 1% | 362 |
| Cantonese | 29,936 | 0 | 0% | 485 |
| Japanese | 13,177 | 0 | 45% | 268 |
| Korean | 8,525 | 0 | 8% | 425 |
| Vietnamese | 8,306 | 0 | 3% | 860 |

- Characters with all five readings (wide set): **3,134**.
- Of those, used in KRDict Sino-Korean words (main set): **1,912**.
- Korean: of 2,672 KRDict characters with a Unihan reading, the first listed reading is the one the KRDict words show for 96.3%; for 98 more a later listed reading is, and that one is used.
- Of the 2,672 characters in the three-language pilot, no reading in the field: Mandarin 0, Cantonese 0, Japanese 7, Korean 0, Vietnamese 758. Without Vietnamese the set is 2,665 characters (four-language table below).

Accuracy can be compared between sources for one target. It cannot be compared between targets, because a language with fewer different syllables is easier to guess.

## Main set: characters in living Sino-Korean vocabulary (1,912 characters, 10-fold held-out)

Share of unseen characters whose target reading is guessed right from the source reading. Baseline = always the target's most common value. "Any reading" counts a guess as right when it equals any reading listed for the character.

| Target | Source | onset | rime | whole syllable (no tone) | any reading | tone |
|---|---|---|---|---|---|---|
| **Mandarin** | baseline | 9% | 14% | 2% | | 36% |
| Mandarin | from Cantonese | 68% | 64% | 55% | 55% | 84% |
| Mandarin | from Vietnamese | 61% | 62% | 46% | 46% | 75% |
| Mandarin | from Korean | 54% | 66% | 41% | 41% | 34% |
| Mandarin | from Japanese | 41% | 51% | 23% | 23% | 37% |
| **Cantonese** | baseline | 12% | 5% | 1% | | 25% |
| Cantonese | from Vietnamese | 69% | 60% | 48% | 48% | 78% |
| Cantonese | from Mandarin | 80% | 52% | 48% | 48% | 74% |
| Cantonese | from Korean | 65% | 69% | 46% | 46% | 32% |
| Cantonese | from Japanese | 47% | 48% | 22% | 22% | 38% |
| **Japanese** | baseline | 18% | 22% | 3% | |  |
| Japanese | from Korean | 60% | 76% | 49% | 60% |  |
| Japanese | from Cantonese | 57% | 71% | 49% | 61% |  |
| Japanese | from Vietnamese | 55% | 74% | 48% | 60% |  |
| Japanese | from Mandarin | 55% | 61% | 41% | 49% |  |
| **Korean** | baseline | 15% | 8% | 1% | |  |
| Korean | from Cantonese | 76% | 57% | 51% | 53% |  |
| Korean | from Vietnamese | 69% | 58% | 49% | 50% |  |
| Korean | from Mandarin | 77% | 43% | 40% | 41% |  |
| Korean | from Japanese | 62% | 49% | 33% | 34% |  |
| **Vietnamese** | baseline | 10% | 5% | 0% | | 26% |
| Vietnamese | from Cantonese | 59% | 52% | 35% | 36% | 78% |
| Vietnamese | from Korean | 54% | 56% | 32% | 33% | 32% |
| Vietnamese | from Mandarin | 66% | 38% | 31% | 31% | 64% |
| Vietnamese | from Japanese | 45% | 38% | 17% | 17% | 36% |

**Whole-syllable accuracy, source in rows, target in columns**

| from \ to | Mandarin | Cantonese | Japanese | Korean | Vietnamese |
|---|---|---|---|---|---|
| Mandarin |  | 48% | 41% | 40% | 31% |
| Cantonese | 55% |  | 49% | 51% | 35% |
| Japanese | 23% | 22% |  | 33% | 17% |
| Korean | 41% | 46% | 49% |  | 32% |
| Vietnamese | 46% | 48% | 48% | 49% |  |

Stability: with two other random splits of the main set, no whole-syllable cell moves by more than 2.7%.

### Is the best source really better than the next one? (main set, whole syllable)

Counted on the same held-out characters: how many only the first source gets right, how many only the second. The p value is a two-sided sign test on those two counts, for one split. Another split moves a cell by up to 3 points, so read p between 0.01 and 0.1 as no finding.

| Target | 1st source | 2nd source | only 1st right | only 2nd right | p | 2nd | 3rd | only 2nd right | only 3rd right | p |
|---|---|---|---|---|---|---|---|---|---|---|
| Mandarin | Cantonese | Vietnamese | 412 | 250 | <0.001 | Vietnamese | Korean | 359 | 264 | <0.001 |
| Cantonese | Vietnamese | Mandarin | 362 | 357 | 0.881 | Mandarin | Korean | 372 | 345 | 0.332 |
| Japanese | Korean | Cantonese | 278 | 277 | 1.000 | Cantonese | Vietnamese | 316 | 293 | 0.373 |
| Korean | Cantonese | Vietnamese | 379 | 338 | 0.135 | Vietnamese | Mandarin | 418 | 251 | <0.001 |
| Vietnamese | Cantonese | Korean | 283 | 236 | 0.043 | Korean | Mandarin | 286 | 250 | 0.131 |

| Question | only first right | only second right | p |
|---|---|---|---|
| Guessing Korean: Cantonese against Mandarin | 421 | 213 | <0.001 |
| Guessing Japanese: Cantonese against Mandarin | 347 | 180 | <0.001 |
| Guessing Vietnamese: Cantonese against Mandarin | 297 | 214 | <0.001 |
| Guessing Mandarin: Korean against Japanese | 465 | 126 | <0.001 |
| Guessing Cantonese: Korean against Japanese | 583 | 122 | <0.001 |

## Knowing two languages (main set, whole syllable)

The guess uses the pair of source values when 3 or more training characters share it, and otherwise the more confident of the two one-language guesses. Gain = two languages against the better one alone, on the same characters. Part of a small gain can come from the lookup being weak with one source. The Korean table further down repeats the comparison with the second model, and only gains that show there too should be trusted.

| Target | two sources | accuracy | better one alone | accuracy | only the pair right | only the single right | p |
|---|---|---|---|---|---|---|---|
| Mandarin | Cantonese + Vietnamese | 61% | Cantonese | 55% | 298 | 176 | <0.001 |
| Mandarin | Cantonese + Korean | 59% | Cantonese | 55% | 242 | 167 | <0.001 |
| Mandarin | Cantonese + Japanese | 56% | Cantonese | 55% | 210 | 174 | 0.074 |
| Mandarin | Korean + Vietnamese | 52% | Vietnamese | 46% | 264 | 159 | <0.001 |
| Mandarin | Japanese + Vietnamese | 46% | Vietnamese | 46% | 194 | 187 | 0.759 |
| Mandarin | Japanese + Korean | 44% | Korean | 41% | 219 | 160 | 0.003 |
| Cantonese | Mandarin + Korean | 68% | Mandarin | 48% | 497 | 103 | <0.001 |
| Cantonese | Mandarin + Vietnamese | 66% | Vietnamese | 48% | 423 | 71 | <0.001 |
| Cantonese | Mandarin + Japanese | 59% | Mandarin | 48% | 381 | 164 | <0.001 |
| Cantonese | Korean + Vietnamese | 57% | Vietnamese | 48% | 294 | 120 | <0.001 |
| Cantonese | Japanese + Vietnamese | 52% | Vietnamese | 48% | 216 | 149 | <0.001 |
| Cantonese | Japanese + Korean | 48% | Korean | 46% | 206 | 166 | 0.043 |
| Japanese | Korean + Vietnamese | 56% | Korean | 49% | 300 | 180 | <0.001 |
| Japanese | Cantonese + Vietnamese | 54% | Cantonese | 49% | 298 | 204 | <0.001 |
| Japanese | Mandarin + Vietnamese | 53% | Vietnamese | 48% | 219 | 127 | <0.001 |
| Japanese | Cantonese + Korean | 52% | Korean | 49% | 200 | 143 | 0.002 |
| Japanese | Mandarin + Korean | 52% | Korean | 49% | 230 | 176 | 0.008 |
| Japanese | Mandarin + Cantonese | 51% | Cantonese | 49% | 200 | 165 | 0.075 |
| Korean | Mandarin + Vietnamese | 57% | Vietnamese | 49% | 291 | 134 | <0.001 |
| Korean | Cantonese + Vietnamese | 57% | Cantonese | 51% | 327 | 218 | <0.001 |
| Korean | Mandarin + Cantonese | 57% | Cantonese | 51% | 282 | 174 | <0.001 |
| Korean | Mandarin + Japanese | 55% | Mandarin | 40% | 404 | 129 | <0.001 |
| Korean | Cantonese + Japanese | 54% | Cantonese | 51% | 263 | 212 | 0.022 |
| Korean | Japanese + Vietnamese | 54% | Vietnamese | 49% | 231 | 141 | <0.001 |
| Vietnamese | Mandarin + Korean | 51% | Korean | 32% | 428 | 70 | <0.001 |
| Vietnamese | Mandarin + Cantonese | 47% | Cantonese | 35% | 342 | 114 | <0.001 |
| Vietnamese | Cantonese + Korean | 44% | Cantonese | 35% | 305 | 131 | <0.001 |
| Vietnamese | Cantonese + Japanese | 44% | Cantonese | 35% | 330 | 162 | <0.001 |
| Vietnamese | Mandarin + Japanese | 43% | Mandarin | 31% | 382 | 139 | <0.001 |
| Vietnamese | Japanese + Korean | 42% | Korean | 32% | 297 | 113 | <0.001 |

## Where the Cantonese advantage comes from (main set)

Characters grouped by the end of their Cantonese syllable. Mandarin lost the final p, t, k and merged final m into n. Cantonese, Korean and Japanese each kept a trace of them.

| Cantonese syllable | characters | target | rime right: from Mandarin | from Cantonese | onset right: from Mandarin | from Cantonese | whole syllable: from Mandarin | from Cantonese |
|---|---|---|---|---|---|---|---|---|
| ends in p, t or k | 370 | Korean | 14% | 55% | 71% | 73% | 11% | 45% |
| ends in p, t or k | 370 | Japanese | 21% | 64% | 52% | 55% | 13% | 39% |
| ends in m | 90 | Korean | 13% | 57% | 72% | 76% | 6% | 43% |
| ends in m | 90 | Japanese | 88% | 81% | 63% | 61% | 62% | 54% |
| all other | 1452 | Korean | 52% | 58% | 79% | 77% | 50% | 53% |
| all other | 1452 | Japanese | 69% | 72% | 55% | 57% | 46% | 52% |

## Check with a second model (main set, whole syllable)

Logistic regression on the source onset, rime, tone and their combinations, chosen before looking, same folds. It guesses onset and rime separately. The question is only whether the order of sources stays the same.

It does where the gap is large: Cantonese stays about 10 points ahead of Mandarin for guessing Korean and Japanese, and Japanese stays last. The top places for the Cantonese, Japanese and Korean targets are ties and change order between the two models. Vietnamese as a source gains 6 to 10 points under this model and the other sources 1 to 5, so the simple lookup undersells a source with many different syllables. The lookup's "Cantonese ahead of Vietnamese for guessing Mandarin" (p<0.001 above) shrinks to 59% against 56% here and is not a finding.

| from \ to | Mandarin | Cantonese | Japanese | Korean | Vietnamese |
|---|---|---|---|---|---|
| Mandarin |  | 52% | 42% | 45% | 32% |
| Cantonese | 59% |  | 53% | 55% | 37% |
| Japanese | 24% | 24% |  | 34% | 18% |
| Korean | 44% | 50% | 51% |  | 35% |
| Vietnamese | 56% | 57% | 54% | 55% |  |

| Target | order of sources, lookup | order of sources, logistic regression |
|---|---|---|
| Mandarin | Cantonese 55% > Vietnamese 46% > Korean 41% > Japanese 23% | Cantonese 59% > Vietnamese 56% > Korean 44% > Japanese 24% |
| Cantonese | Vietnamese 48% > Mandarin 48% > Korean 46% > Japanese 22% | Vietnamese 57% > Mandarin 52% > Korean 50% > Japanese 24% |
| Japanese | Korean 49% > Cantonese 49% > Vietnamese 48% > Mandarin 41% | Vietnamese 54% > Cantonese 53% > Korean 51% > Mandarin 42% |
| Korean | Cantonese 51% > Vietnamese 49% > Mandarin 40% > Japanese 33% | Vietnamese 55% > Cantonese 55% > Mandarin 45% > Japanese 34% |
| Vietnamese | Cantonese 35% > Korean 32% > Mandarin 31% > Japanese 17% | Cantonese 37% > Korean 35% > Mandarin 32% > Japanese 18% |

## Wide set: every character with all five readings (3,134 characters, 10-fold held-out)

Share of unseen characters whose target reading is guessed right from the source reading. Baseline = always the target's most common value. "Any reading" counts a guess as right when it equals any reading listed for the character.

| Target | Source | onset | rime | whole syllable (no tone) | any reading | tone |
|---|---|---|---|---|---|---|
| **Mandarin** | baseline | 9% | 13% | 1% | | 33% |
| Mandarin | from Cantonese | 68% | 70% | 59% | 59% | 84% |
| Mandarin | from Vietnamese | 59% | 60% | 45% | 45% | 69% |
| Mandarin | from Korean | 55% | 68% | 44% | 44% | 37% |
| Mandarin | from Japanese | 43% | 54% | 26% | 26% | 36% |
| **Cantonese** | baseline | 11% | 5% | 1% | | 25% |
| Cantonese | from Mandarin | 78% | 56% | 51% | 51% | 74% |
| Cantonese | from Korean | 63% | 71% | 47% | 47% | 37% |
| Cantonese | from Vietnamese | 65% | 59% | 45% | 45% | 73% |
| Cantonese | from Japanese | 49% | 50% | 25% | 25% | 38% |
| **Japanese** | baseline | 18% | 23% | 4% | |  |
| Japanese | from Cantonese | 62% | 72% | 54% | 65% |  |
| Japanese | from Korean | 64% | 77% | 54% | 64% |  |
| Japanese | from Vietnamese | 56% | 72% | 49% | 59% |  |
| Japanese | from Mandarin | 60% | 62% | 44% | 53% |  |
| **Korean** | baseline | 15% | 8% | 1% | |  |
| Korean | from Cantonese | 76% | 62% | 54% | 55% |  |
| Korean | from Vietnamese | 67% | 55% | 47% | 48% |  |
| Korean | from Mandarin | 75% | 47% | 43% | 44% |  |
| Korean | from Japanese | 64% | 51% | 34% | 35% |  |
| **Vietnamese** | baseline | 9% | 4% | 0% | | 27% |
| Vietnamese | from Cantonese | 59% | 46% | 29% | 30% | 72% |
| Vietnamese | from Korean | 52% | 49% | 29% | 30% | 34% |
| Vietnamese | from Mandarin | 61% | 33% | 26% | 26% | 58% |
| Vietnamese | from Japanese | 46% | 34% | 16% | 17% | 34% |

**Whole-syllable accuracy, source in rows, target in columns**

| from \ to | Mandarin | Cantonese | Japanese | Korean | Vietnamese |
|---|---|---|---|---|---|
| Mandarin |  | 51% | 44% | 43% | 26% |
| Cantonese | 59% |  | 54% | 54% | 29% |
| Japanese | 26% | 25% |  | 34% | 16% |
| Korean | 44% | 47% | 54% |  | 29% |
| Vietnamese | 45% | 45% | 49% | 47% |  |

## Check on Japanese: main-set characters with one listed on'yomi only (1,052 characters)

If Japanese is a weak source only because the wrong one of several readings was picked, it should catch up here.

| from \ to | Mandarin | Cantonese | Japanese | Korean | Vietnamese |
|---|---|---|---|---|---|
| Mandarin |  | 46% | 45% | 41% | 29% |
| Cantonese | 50% |  | 55% | 47% | 33% |
| Japanese | 27% | 23% |  | 34% | 18% |
| Korean | 38% | 43% | 57% |  | 27% |
| Vietnamese | 40% | 44% | 51% | 42% |  |

## Four languages, without Vietnamese (2,665 characters in KRDict words)

| from \ to | Mandarin | Cantonese | Japanese | Korean |
|---|---|---|---|---|
| Mandarin |  | 52% | 43% | 42% |
| Cantonese | 56% |  | 53% | 53% |
| Japanese | 27% | 26% |  | 37% |
| Korean | 42% | 50% | 53% |  |

## Korean words

KRDict words written fully in characters, one hangul syllable per character: 17,530. Words whose characters are all in the four-language set: 17,496 (100%); 9,323 of them have two characters.

The written syllable differs from the character's usual reading in 4.0% of first syllables (initial-sound rule and other variant readings) and 0.7% of later syllables. "As written" scores against the spelling of the word, so that share is lost for every source. "Usual reading" scores against the usual reading of each character.

Characters are held out, words are not: a word counts as right when every one of its characters was guessed right while that character was unseen. These are dictionary words, each counted once, not words weighted by how often they are used.

Lookup figures are for three random splits (lowest to highest). The logistic regression is the second model, one split.

| Source known | characters right: lookup | characters right: logistic | whole word right: lookup | whole word right: logistic | whole word as written: lookup |
|---|---|---|---|---|---|
| blind guess | 1% |  | 0% |  | 0% |
| Mandarin + Cantonese | 58% to 59% | 66% | 31% to 34% | 38% | 30% to 32% |
| Cantonese + Japanese | 58% | 67% | 29% to 30% | 38% | 28% to 29% |
| Mandarin + Japanese | 56% to 57% | 64% | 27% | 32% | 26% |
| Cantonese | 52% to 53% | 57% | 21% to 23% | 24% | 20% to 22% |
| Mandarin | 41% to 42% | 45% | 10% to 11% | 12% | 10% to 11% |
| Japanese | 36% to 37% | 36% | 8% | 8% | 7% to 8% |

Second language against the better single language, both with logistic regression, same characters:

| two sources | better one alone | only the pair right | only the single right | p |
|---|---|---|---|---|
| Mandarin + Cantonese 66% | Cantonese 57% | 361 | 141 | <0.001 |
| Mandarin + Japanese 64% | Mandarin 45% | 633 | 103 | <0.001 |
| Cantonese + Japanese 67% | Cantonese 57% | 408 | 143 | <0.001 |

## Limits

- One reading per character. Japanese lists several on'yomi for 45% of the main set and the listed order is mixed.
- The Vietnamese field mixes Sino-Vietnamese readings with native (Nôm) readings and was not separated. Every Vietnamese cell is provisional and no claim rests on it.
- Units are spelling units of each romanisation (for example pinyin y and w count as onsets).
- The lookup is deliberately simple. The logistic regression shows how much a different model changes the picture.
- Korean words only. Japanese compounds change their readings inside a word (doubling, voicing), which is a separate question.

## Harder split: phonetic families held out together (main set, whole syllable)

Characters that share a phonetic component often share a reading. Here every character of one phonetic family (Unihan kPhonetic) is in the same fold, so the test characters come from families never seen in training. 1,908 of 1,912 characters have a family (982 families); the rest are their own group.

| from \ to | Mandarin | Cantonese | Japanese | Korean | Vietnamese |
|---|---|---|---|---|---|
| Mandarin |  | 43% | 34% | 33% | 26% |
| Cantonese | 50% |  | 45% | 46% | 30% |
| Japanese | 21% | 20% |  | 30% | 16% |
| Korean | 36% | 42% | 46% |  | 29% |
| Vietnamese | 41% | 44% | 45% | 43% |  |

| Question | random split | family split | only first right | only second right | p |
|---|---|---|---|---|---|
| Guessing Korean: Cantonese against Mandarin | 51% vs 40% | 46% vs 33% | 444 | 187 | <0.001 |
| Guessing Japanese: Cantonese against Mandarin | 49% vs 41% | 45% vs 34% | 373 | 159 | <0.001 |
| Guessing Vietnamese: Cantonese against Mandarin | 35% vs 31% | 30% vs 26% | 301 | 207 | <0.001 |

## Family-level check (main set, phonetic families held out)

Characters in one phonetic family are not independent. Here the difference between Cantonese and Mandarin as sources is resampled by family (2,000 bootstrap draws over the families), and a sign test is run over families instead of characters.

| Target | Cantonese minus Mandarin | 95% interval (families resampled) | families Cantonese better | families Mandarin better | p |
|---|---|---|---|---|---|
| Korean | 13.4 points | 10.6 to 16.5 | 302 | 124 | <0.001 |
| Japanese | 11.2 points | 8.3 to 13.9 | 260 | 118 | <0.001 |

## Coda groups combined (main set, random split, whole syllable)

| Target | group | characters | from Mandarin | from Cantonese | Cantonese minus Mandarin (points) | share of the net advantage |
|---|---|---|---|---|---|---|
| Korean | -p, -t, -k or -m | 460 | 9.8% | 44.8% | 35.0 | 77% |
| Korean | other | 1452 | 49.9% | 53.1% | 3.2 | 23% |
| Japanese | -p, -t, -k or -m | 460 | 22.8% | 42.4% | 19.6 | 54% |
| Japanese | other | 1452 | 46.3% | 51.6% | 5.3 | 46% |

Gap for Korean, random split: 10.9 points; family split: 13.4. Main-set characters listing more than one kPhonetic class: 442.

