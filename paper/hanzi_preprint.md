# Is Cantonese a better guide than Mandarin to Korean and Japanese character readings? A five-language comparison

Peter Pang · Preprint v0.6, December 2026 · Code and data: https://github.com/chessy795/hanzi-readings


## Abstract

Many learners of Korean and Japanese already know Chinese characters through Mandarin or Cantonese, and teachers often tell them that this knowledge will help them guess how the borrowed Sino-Korean and Sino-Japanese words are pronounced. How much it helps, and whether the variety they know matters, has rarely been measured. Using the Unicode Han database and the Korean Basic Dictionary, we took the 1,912 characters that occur in Sino-Korean dictionary words and have readings in Mandarin, Cantonese, Japanese (on'yomi), Korean and Vietnamese, and asked how often a simple, readable rule table learned from one language guesses a character's reading in another, scored on characters held out from training. Cantonese was the better guide: it guessed the whole Korean syllable for 51% of unseen characters against 40% for Mandarin, and the Japanese syllable for 49% against 41%. When characters linked by any shared phonetic component were held out together, the gap widened (46% against 34% for Korean). Most of the advantage sat in the 460 characters whose Cantonese syllable ends in -p, -t, -k or -m, codas Standard Mandarin lost: for these, the Korean syllable was guessed right for 45% of characters from Cantonese against 10% from Mandarin, which accounts for about three quarters of the net Korean advantage. Combining the character guesses into 17,496 Sino-Korean dictionary words (on a four-language set of 2,665 characters), Mandarin plus Cantonese got every character of 31% to 34% of words right, against 10% to 11% for Mandarin alone. Japanese on'yomi was the weakest guide to every other language. The rule tables and code are openly available, so teachers can see which correspondences are dependable and which are not.

**Keywords:** Sino-Korean; Sino-Japanese; Cantonese; Mandarin; character readings; cross-linguistic transfer; learner resources

## 1. Introduction

A Hong Kong student starting Korean meets 학교 "school" and 학생 "student" in the first week. Both are spelled with 학 *hak* for the character 學, which the student reads *hok6* in Cantonese. A classmate from Beijing reads the same character *xué*. The Cantonese reading keeps the coda *-k* that Korean also keeps, and the Standard Mandarin reading has lost it. Teachers and textbooks often tell learners from Chinese-speaking backgrounds that their character knowledge will help with Korean and Japanese vocabulary, and it is long known that Cantonese keeps more of the Middle Chinese codas that Korean and Japanese borrowed (Im & Kim, 2020; Kurosawa, 2012; Uni & Miller, 2015). What learners and teachers lack is a number: how often does knowing a character's reading in one language let you guess it in another, and how much does the variety you know change that?

### 1.1 What has been measured

Work on reading correspondences for learners has mostly paired Mandarin with one target language. Luo, Yang and Sun (2018) measured how consistently Korean syllables correspond to Mandarin syllables for the characters of the Korean basic Hanja list, with learners of Korean in mind. Luo, Yang, Sun and Chen (2019) broke the comparison down into initials and rimes and tried the resulting rules on ten frequent characters. Wang (2016) drew correspondence rules from Mandarin to Japanese on'yomi for the kanji of the Japanese Language Proficiency Test level 2, separately for each historical stratum. Both describe correspondences within the characters the rules came from, and neither includes Cantonese. Cantonese has been compared with Korean and Japanese in qualitative comparisons and small teaching studies. Im and Kim (2020) set the entering-tone and nasal codas of Guangzhou Cantonese beside those of Sino-Korean and argued that Cantonese speakers can use them. Kurosawa (2012) built teaching materials on entering-tone kanji for Chinese-speaking learners of Japanese, and Uni and Miller (2015) gave 30 Cantonese-speaking learners in Malaysia the Cantonese readings for 50 Japanese words with entering-tone kanji as cues and found large score gains, without a Mandarin comparison. None of these studies compares Cantonese and Mandarin on the same characters, or scores how well a rule learned from some characters guesses others.

Computational work has predicted readings across Chinese varieties and related languages. Nguyen, Ngo and Chen (2018) trained a neural model on the same Unicode data to predict Cantonese pronunciations from a character's shape and its Mandarin, Korean and Vietnamese readings. The SIGTYP 2022 shared task predicted reflexes of cognate words across many language families (List, Vylomova, Forkel, Hill, & Cotterell, 2022), and List (2019) inferred sound correspondence patterns across many languages automatically. Chang, Cui, Kim and Mortensen (2022) compiled the WikiHan dataset of Middle Chinese and eight modern varieties and tested neural reconstruction of Middle Chinese on it, Lu, Wang and Mortensen (2024) improved such reconstruction by reranking candidates with a model that predicts the modern reflexes, Luo and Sun (2025) reconstructed the Middle Chinese consonants from a rhyme dictionary and modern dialects, and Liu, Shi, Zhou and Zhang (2026) tested whether language models can learn the sound laws that lead from Middle Chinese to modern dialects. These studies aim at accurate prediction or reconstruction, mostly within Chinese. They do not take Sino-Korean or Sino-Japanese readings as targets, and their models are not meant to be read by a learner.

Learner studies give a mixed picture of whether a similar reading helps. Lee-Kim, Ren and Mok (2021) found that phonological similarity between Cantonese and Sino-Korean readings helped Cantonese learners of Korean in naming, though not in translation; they did not test Mandarin-speaking learners or Japanese. Wong, Hemelstrand and Inoue (2025) found little overall effect of phonological similarity on lexical decision by Cantonese-Japanese bilinguals once word frequency and proficiency were taken into account, and Xu, Yoshihara, Lupker and Nakayama (2026) found with Chinese-Japanese bilinguals that similarity helped naming but not lexical decision.

The coda difference between Cantonese and Mandarin is therefore not new. To our knowledge, what has not been done is to compare Cantonese, Mandarin and the two together as predictors of Sino-Korean and Sino-Japanese readings on characters held out from training, with characters that share a phonetic component held out together, and to measure how much of the difference comes from the codas Cantonese kept.

### 1.2 The aims of this paper

We ask three questions, each with the learner in mind:

- How often does a reading in one language predict the reading of the same character in another, for every pair of five languages, on one shared set of characters?
- Is Cantonese a better guide than Mandarin to Korean, Japanese and Vietnamese readings, and if so, where does the advantage come from?
- How much does knowing two languages add, and what does this mean for whole Korean words?

We use simple lookup tables, whose most general entries can be read as rules (for example, "Cantonese coda -k is Korean coda -k in most characters"), and check the main results with a second, statistical model and with a harder held-out split.

## 2. Method

### 2.1 Characters and readings

Readings came from the Unicode Han database (Unicode Standard Annex #38, Unicode 18.0): Mandarin (kMandarin), Cantonese (kCantonese, Jyutping), Japanese on'yomi (kJapaneseOn), Korean (kHangul) and Vietnamese (kVietnamese). We used the first listed reading that our parser could read. For Korean, we checked this against the Korean Basic Dictionary (KRDict, National Institute of Korean Language): of 2,672 characters with a Unihan reading used in KRDict Sino-Korean words, the first listed reading was the one the words show for 96.3%, and for 98 more characters a later listed reading was the one used, so we used that one.

The **main set** is the 1,912 characters that occur in KRDict words written in characters and have readings in all five languages. Vietnamese readings in Unihan mix Sino-Vietnamese readings with readings of vernacular Nôm characters, so the Vietnamese results are provisional. A four-language set without Vietnamese has 2,665 characters, and a **wide set** of all 3,134 characters with five readings serves as a check.

Each reading was split into an onset, a rime (everything after the onset) and, for Mandarin, Cantonese and Vietnamese, a tone. A "whole syllable" is onset plus rime without tone. Units follow each romanisation's spelling, not a common phonemic analysis: Pinyin *y* and *w* count as onsets and Pinyin abbreviations (*-iu*, *-ui*, *-un*) are kept as spelled, Japanese on'yomi with a second mora (*gaku*, *ichi*) have rimes such as *aku* and *ichi*, and glides sit in the onset in some languages and in the rime in others. This treats each language as a learner sees it written, but it can disadvantage a source whose spelling splits one sound category across several spellings, as Pinyin does.

### 2.2 Guessing a reading

For each pair of languages, a lookup table records, for each source reading in the training characters, which target value occurs most often. To guess an unseen character, the table is consulted from the most specific key to less specific ones, using a key only when three or more training characters share it. For the target onset the keys are the full source syllable with tone, then source onset with tone, then source onset alone; the rime and tone are guessed the same way with the source rime or tone. For the whole syllable the keys are the source syllable with tone, then without tone; when neither qualifies, the guess combines the guessed onset and the guessed rime. With two source languages, the table uses the pair of source values (without tone) when three or more training characters share it, and otherwise, separately for onset, rime and tone, the more confident of the two single-source guesses (the one whose key had the larger share of its training characters agreeing); tone uses the pair of source tones. When the pair of syllables is too rare, the whole-syllable guess combines the two-source onset and the two-source rime. The baseline always guesses the target's most common value. The rule tables we release (RULES.md) are summaries of the simplest keys, counted on all characters; the scored model also uses the more specific keys.

All scores are for characters held out from training, using 10-fold cross-validation. We report the share of unseen characters whose target reading was guessed right. Accuracy can be compared between sources for one target, but not between targets, because a language with fewer distinct syllables is easier to guess.

### 2.3 Checks

Five checks test whether the ordering of sources depends on choices we made.

- **Paired sign tests.** For two sources and one target, we counted the characters only the first source gets right and those only the second gets right, and applied a two-sided sign test.
- **A second model.** A logistic regression on the source onset, rime, tone and their combinations, fixed before looking at results, was run on the same folds.
- **Held-out phonetic families.** Characters that share a phonetic component often share a reading, so a random split lets the model see a test character's relatives. In the harder split, every character of one phonetic family was put in the same fold, using the first class listed in Unihan kPhonetic (Casey's phonetic classes). Of the 1,912 characters, 1,908 have a class, in 982 classes; 442 characters list more than one class, so some relatives can still fall in different folds. In a stricter version, characters linked through any listed class form one group (699 groups, the largest with 31 characters), so no test character shares any class with a training character; this version was also run for Mandarin and Cantonese together and with the logistic regression. Because characters in one family are not independent, we also resampled the Cantonese-Mandarin difference by family (2,000 bootstrap draws) and ran sign tests over families.
- **A measure without a model.** Lai (2024) used entropy to measure how well sound correspondences predict each other. We measured how much a source syllable tells about the target syllable as mutual information *I*, corrected for chance as in adjusted mutual information (Vinh, Epps, & Bailey, 2010): the score is (*I* − *E*) / (*H* − *E*), where *H* is the uncertainty of the target syllable and *E* the mean of *I* when the source syllables are shuffled over the characters (200 shuffles). The score is 0 at chance and 1 when the source fixes the target. Shuffling keeps each source's number of distinct syllables, so a source with many syllables gets no credit for that alone.
- **Weighting by KRDict word count.** Held-out accuracy was recomputed with each character counted once for every occurrence in an eligible KRDict headword (38,948 occurrences), so that characters in many Korean words weigh more. This is a count of dictionary words, not of word use in a corpus, and the Japanese and Vietnamese targets use the same Korean counts.

### 2.4 Korean words

KRDict words written fully in characters, one Hangul syllable per character, give 17,530 words; 17,496 have all characters in the four-language set, and 9,323 of these have two characters. A word counts as guessed right when every one of its characters was guessed right while that character was held out. These are dictionary words, each counted once, not weighted by how often they are used.

## 3. Results

### 3.1 How much one language tells you about another

Table 1 shows whole-syllable accuracy for every pair (without tone, also for the tonal targets). Baselines are low (0% to 3%), so all sources carry real information. Under the lookup, Cantonese has the highest accuracy for guessing Mandarin (55%), Korean (51%) and Vietnamese (35%), and ties with Korean for Japanese (49% each). Only the lead over Mandarin is robust, however. Cantonese is not reliably ahead of Vietnamese for Korean (sign test p = .14) or of Korean for Vietnamese (p = .04, within split-to-split noise), and under the logistic regression Vietnamese ties or leads for several targets (Section 4.1). The lookup needs three training characters per key, which penalises sources with many distinct syllables, such as Vietnamese (860 in the main set) and Cantonese (485), more than Mandarin (362). Japanese on'yomi is the weakest source for every target (17% to 33%). With two other random splits, no cell moved by more than 2.7 points from the first split. On the wide set of 3,134 characters, Cantonese again led Mandarin for Korean (54% against 43%) and Japanese (54% against 44%).

**Table 1.** Whole-syllable accuracy on held-out characters, main set (1,912 characters). Source in rows, target in columns.

| from \ to | Mandarin | Cantonese | Japanese | Korean | Vietnamese |
|---|---|---|---|---|---|
| Mandarin |  | 48% | 41% | 40% | 31% |
| Cantonese | 55% |  | 49% | 51% | 35% |
| Japanese | 23% | 22% |  | 33% | 17% |
| Korean | 41% | 46% | 49% |  | 32% |
| Vietnamese | 46% | 48% | 48% | 49% |  |
| baseline | 2% | 1% | 3% | 1% | 0% |

The weakness of Japanese is not only an artefact of picking one of several listed on'yomi. Among the 1,052 main-set characters with a single listed on'yomi, Japanese still guessed Mandarin for 27% of characters and Korean for 34%, the lowest of all sources. Japanese on'yomi merged many distinctions, which a guesser cannot recover.

Tone carries well between the three tonal languages: Mandarin tone was guessed from Cantonese for 84% of characters, Cantonese tone from Vietnamese for 78%, and Vietnamese tone from Cantonese for 78%.

### 3.2 Cantonese against Mandarin

For guessing Korean, Cantonese got 421 characters right that Mandarin missed, and Mandarin got 213 right that Cantonese missed (p < .001). For Japanese the counts were 347 against 180, and for Vietnamese 297 against 214 (both p < .001). The logistic regression kept Cantonese about 10 points ahead of Mandarin for Korean (55% against 45%) and Japanese (53% against 42%).

The harder split strengthened the result (Table 2). With whole phonetic families held out, accuracies fell by 1 to 7 points, but Mandarin fell more than Cantonese, and the gap for Korean grew from 10.9 to 13.4 points. Resampling by family, the Cantonese advantage was 13.4 points for Korean (95% interval 10.6 to 16.5) and 11.2 points for Japanese (8.3 to 13.9); Cantonese was the better source in 302 families against 124 for Korean and 260 against 118 for Japanese (both p < .001). Under the stricter grouping by every listed class, the gap was 12.5 points for Korean (46.0% against 33.5%) and 9.2 points for Japanese (43.7% against 34.6%; both p < .001, sign tests counted over characters). The logistic regression kept gaps of 11.7 and 10.1 points on the same split, and Mandarin plus Cantonese together reached 51.9% for Korean and 45.4% for Japanese. So the advantage does not depend on having seen a test character's phonetic relatives in training.

**Table 2.** Cantonese against Mandarin as a guide, whole syllable, main set.

| Target | random split | phonetic families held out | only Cantonese right | only Mandarin right | p |
|---|---|---|---|---|---|
| Korean | 51% vs 40% | 46% vs 33% | 444 | 187 | < .001 |
| Japanese | 49% vs 41% | 45% vs 34% | 373 | 159 | < .001 |
| Vietnamese | 35% vs 31% | 30% vs 26% | 301 | 207 | < .001 |

*Note.* Counts and p values are for the family split, counted over characters; Section 3.2 gives the family-level test.

The two further checks agree. On the chance-corrected score, Cantonese reaches 0.62 for Korean against 0.49 for Mandarin, and 0.55 against 0.46 for Japanese. Weighted by KRDict word count, the Cantonese lead grows, to 51.9% against 38.7% for Korean and 47.8% against 36.8% for Japanese. The chance-corrected measure also agrees with the logistic regression on Vietnamese: as a source it scores highest for Korean (0.68), so the lookup understates it (Section 4.1).

### 3.3 Where the advantage comes from

Standard Mandarin lost the Middle Chinese stop codas -p, -t, -k and merged the nasal coda -m into -n (for the Middle Chinese system, see Baxter & Sagart, 2014). Cantonese keeps all four. Sino-Korean keeps -p and -k, has -l (ㄹ) where Middle Chinese had -t, and keeps -m. Sino-Japanese on'yomi has -ku or -ki for -k and -tsu or -chi for -t, but -p was weakened and in modern readings mostly merged into long vowels (合 *gō*, 入 *nyū*), and its moraic nasal ん covers both -m and -n. Cantonese itself lost labial codas after labial onsets (品 *ban2*, 法 *faat3*), so grouping by modern Cantonese coda is not the same as grouping by Middle Chinese coda. Table 3 groups characters by the coda of their modern Cantonese syllable; this grouping describes where the advantage lies and is not itself a historical test. For the 370 characters ending in -p, -t or -k, the Korean rime was guessed right for 55% from Cantonese against 14% from Mandarin, and the whole Korean syllable for 45% against 11%. For the 90 characters ending in -m, Korean was guessed right for 43% from Cantonese against 6% from Mandarin. Over all 460 characters together, the Korean syllable was guessed right for 45% from Cantonese against 10% from Mandarin. These 460 characters (24% of the main set) account for about 77% of the net Korean advantage of Cantonese and 54% of the net Japanese advantage. For the 1,452 other characters, Cantonese still leads, by 3.2 points for Korean (53.1% against 49.9%) and 5.3 points for Japanese (51.6% against 46.3%). We did not separate how much of this smaller lead comes from how the readings are spelled and how much from older distinctions that Cantonese kept and Mandarin merged. Japanese shows the coda effect for stop-final characters (39% against 13%) but not for -m, where Mandarin is ahead (62% against 54%): Japanese ん, like Mandarin -n, merged the two nasals, so the Cantonese -m/-n distinction gives no help and its many distinct rimes cost the lookup some training support.

**Table 3.** Whole-syllable accuracy by the end of the Cantonese syllable, main set.

| Cantonese syllable ends in | characters | Korean: from Mandarin | Korean: from Cantonese | Japanese: from Mandarin | Japanese: from Cantonese |
|---|---|---|---|---|---|
| -p, -t or -k | 370 | 11% | 45% | 13% | 39% |
| -m | 90 | 6% | 43% | 62% | 54% |
| other | 1,452 | 50% | 53% | 46% | 52% |

### 3.4 Knowing two languages, and whole Korean words

A second source language helps. For Korean on the main set, Mandarin plus Cantonese guessed 57% of characters with the lookup against 51% for Cantonese alone. On the four-language set (2,665 characters), the logistic regression gave 66% against 57% (361 characters only the pair got right, 141 only Cantonese, p < .001).

For whole Korean words the differences compound, because every character must be right (Table 4). Mandarin alone guessed 10% to 11% of words, Cantonese alone 21% to 23%, and both together 31% to 34% (38% with the logistic regression). These scores are against each character's usual Korean reading. Scored against the written Hangul spelling, which differs from the usual reading in 4.0% of first syllables (for example, through the initial-sound rule) and 0.7% of later ones, the lookup figures are 10% to 11%, 20% to 22% and 30% to 32%. Because the Korean label of each character was itself chosen from the KRDict words (Section 2.1), the word test is not fully independent of the labels; it shows how character-level differences add up in words, not a separate validation.

**Table 4.** Share of 17,496 KRDict Sino-Korean words with every character guessed right while held out. Lookup: range over three random splits; logistic: one split.

| Source known | characters right (lookup) | characters right (logistic) | whole word right (lookup) | whole word right (logistic) |
|---|---|---|---|---|
| Mandarin + Cantonese | 58% to 59% | 66% | 31% to 34% | 38% |
| Cantonese + Japanese | 58% | 67% | 29% to 30% | 38% |
| Mandarin + Japanese | 56% to 57% | 64% | 27% | 32% |
| Cantonese | 52% to 53% | 57% | 21% to 23% | 24% |
| Mandarin | 41% to 42% | 45% | 10% to 11% | 12% |
| Japanese | 36% to 37% | 36% | 8% | 8% |

## 4. Discussion

A Cantonese speaker learning Korean or Japanese starts with a measurably better guide to Sino-Xenic readings than a Mandarin speaker: about one more character in ten is guessed right, and about twice as many whole Sino-Korean words. Most of the advantage is concentrated in a small set of correspondences. Characters ending in -p, -t, -k and -m make up about a quarter of the main set, and for them the Cantonese reading turns a near-hopeless guess from Mandarin into a better-than-even one for Korean rimes. For the remaining three quarters, Cantonese keeps a smaller lead of 3 to 5 points.

These are properties of the readings, not yet evidence about learners. They measure what two simple models recover from a source reading; learner accuracy remains unmeasured. The learner studies above suggest that the cue matters most when learners read words aloud (Lee-Kim et al., 2021; Xu et al., 2026) and less or not at all in silent lexical decision and in translation (Lee-Kim et al., 2021; Wong et al., 2025; Xu et al., 2026). They also point to material teachers could try. Cantonese-speaking learners could be shown that their codas carry over: Cantonese -k usually corresponds to Korean -k (學 *hok6*, 학 *hak*) and Japanese -ku or -ki, Cantonese -p to Korean -p (十 *sap6*, 십 *sip*), Cantonese -t to Korean -l (一 *jat1*, 일 *il*), and Cantonese -m to Korean -m (三 *saam1*, 삼 *sam*). Mandarin readings offer no such cue for these characters. The rule tables we release give, for each direction, the ten onset and ten rime rules that cover the most characters, with how often each holds and example characters ranked by how many KRDict words use them. Because rimes are whole spelling units, a coda correspondence is spread over several rime rules there; a teaching version would state it once per coda.

The weakness of Japanese on'yomi as a source is a reminder that correspondences are not symmetric. Japanese keeps traces of the stop codas, so Cantonese predicts Japanese well, but Japanese merged many onsets, vowels and the two nasal codas, so a Japanese reading predicts the other languages poorly.

### 4.1 Limitations

The lookup tables are deliberately simple. The logistic regression gains 1 to 10 points over them, most for Vietnamese as a source, so our accuracies are not the best achievable, and they are not comparable with Nguyen et al. (2018), who used other inputs, data and evaluation. Our claims concern the ordering of sources, which held under both models for the large gaps. Where the top sources are close, the order changes: under the logistic regression Vietnamese leads for Cantonese (57% against 52% for Mandarin) and narrowly for Japanese (54% against 53%), and ties with Cantonese for Korean (55%). Japanese on'yomi in Unihan mix the Go-on and Kan-on strata in one field, so part of Japanese's weakness as a source may come from choosing one listed reading of mixed origin. The Korean labels, unlike the others, were checked against a modern dictionary. Units follow spelling rather than a common phonemic analysis (Section 2.1). We used one reading per character, so polyphonic characters are scored against their first or KRDict-matched reading, and counting any listed reading as right raises Japanese-target scores by up to 12 points (keeping Cantonese ahead of Mandarin, 61% against 49%) but changes the other targets by at most 2. Vietnamese readings are provisional. Korean word results count dictionary entries equally, not weighted by use, and use labels chosen from the same dictionary. Finally, we measured what a reading predicts, not what learners actually do; whether learners can use these rules is a question for a teaching study.

## 5. Conclusion

On one set of 1,912 characters, a Cantonese reading guesses the Korean and Japanese reading of a character about 10 points more often than a Mandarin reading, and the gap holds or grows when characters sharing a phonetic component are unseen. Most of the advantage comes from characters with Cantonese codas -p, -t, -k and -m. Combining Mandarin and Cantonese roughly triples the share of Sino-Korean dictionary words whose every character is guessed right from Mandarin alone; Cantonese plus Japanese does about as well. The rule tables and code are released for teachers and researchers.

## Declarations

**Funding.** None. **Competing interests.** None. **Data availability.** Unihan is distributed by the Unicode Consortium under the Unicode License. The derived reading table, rule tables (RULES.md), full results (RESULTS.md, EXTRAS.md, FAMILIES_ALL.md) and code (readings.py, extras.py, families_all.py) are at the repository above. KRDict words were used to select characters, to choose the Korean reading where Unihan lists several, and to form the word test; KRDict data are not redistributed and are available from the National Institute of Korean Language under its terms of use. **Use of language models.** Claude (Anthropic) assisted with coding and writing; the author checked all results and is responsible for the content.

## Open practices statement

All code and derived data are openly available at the repository above. The study was not preregistered.

## References

Baxter, W. H., & Sagart, L. (2014). *Old Chinese: A new reconstruction*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199945375.001.0001

Chang, K., Cui, C., Kim, Y., & Mortensen, D. R. (2022). WikiHan: A new comparative dataset for Chinese languages. In *Proceedings of the 29th International Conference on Computational Linguistics* (pp. 3563–3569). https://aclanthology.org/2022.coling-1.314/

Im, J., & Kim, M. (2020). 廣東 粤語와 한국 한자어의 음운 비교 연구: 入聲韻, 陽聲韻을 중심으로 [A phonological comparison of Cantonese and Sino-Korean words: Entering-tone and nasal-coda rhymes]. *中國學 (Journal of Chinese Studies), 73*, 149–166. https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE10625732

Kurosawa, A. (2012). *Development of teaching materials on the on reading of kanji for L1-Chinese-speaking learners of Japanese: With a focus on Sino-Japanese words that include nissho or entering tone* (KAKENHI 21520522 final report). https://kaken.nii.ac.jp/en/grant/KAKENHI-PROJECT-21520522/

Lai, Y. (2024). Mutual predictiveness of sound correspondences for reconstruction and language subgrouping: The case of Gyalrongic preinitials. *Diachronica*. https://doi.org/10.1075/dia.23025.lai

Lee-Kim, S.-I., Ren, X., & Mok, P. (2021). Phonological similarity effects in cross-script word processing: Evidence from Sino-Korean word processing by Cantonese learners. *The Mental Lexicon, 16*(2-3), 325–361. https://doi.org/10.1075/ml.20001.lee

List, J.-M. (2019). Automatic inference of sound correspondence patterns across multiple languages. *Computational Linguistics, 45*(1), 137–161. https://doi.org/10.1162/coli_a_00344

List, J.-M., Vylomova, E., Forkel, R., Hill, N., & Cotterell, R. (2022). The SIGTYP 2022 shared task on the prediction of cognate reflexes. In *Proceedings of the 4th Workshop on Research in Computational Linguistic Typology and Multilingual NLP*. https://doi.org/10.18653/v1/2022.sigtyp-1.7

Liu, Y., Shi, S., Zhou, Y., & Zhang, X. (2026). Would LLMs be good historical linguists and Chinese dialect learners? In *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 18231–18256). https://doi.org/10.18653/v1/2026.acl-long.831

Lu, L., Wang, J., & Mortensen, D. R. (2024). Improved neural protoform reconstruction via reflex prediction. In *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)* (pp. 8683–8707). https://aclanthology.org/2024.lrec-main.762/

Luo, X., & Sun, W. (2025). Phonetic reconstruction of the consonant system of Middle Chinese via mixed integer optimization. *Transactions of the Association for Computational Linguistics, 13*, 424–441. https://doi.org/10.1162/tacl_a_00742

Luo, X., Yang, Y., & Sun, J. (2018). A study on the Korean and Chinese pronunciation of Chinese characters and learning Korean as a second language. In *Proceedings of the 32nd Pacific Asia Conference on Language, Information and Computation*. https://aclanthology.org/Y18-1050/

Luo, X., Yang, Y., Sun, J., & Chen, N. (2019). Correspondence between the Korean and Mandarin Chinese pronunciations of Chinese characters: A comparison at the sub-syllabic level. *Buckeye East Asian Linguistics, 4*, 46–56. https://kb.osu.edu/bitstreams/ac3dacfa-8519-4211-8d31-3c16be8008d5/download

National Institute of Korean Language. (n.d.). *Korean Basic Dictionary* (한국어기초사전). https://krdict.korean.go.kr

Nguyen, M., Ngo, G. H., & Chen, N. F. (2018). Multimodal neural pronunciation modeling for spoken languages with logographic origin. In *Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing*. https://doi.org/10.18653/v1/d18-1320

Uni, K., & Miller, P. C. (2015). Malaysian university students and Japanese: The effectiveness of using Cantonese in the phonetic teaching of kanji. *Akita International University Global Review, 7*, 1–22. https://doi.org/10.50866/aiugr.7.0_1

Unicode Consortium. (2026). *Unicode Standard Annex #38: Unicode Han Database (Unihan)*, Unicode 18.0. https://www.unicode.org/reports/tr38/

Vinh, N. X., Epps, J., & Bailey, J. (2010). Information theoretic measures for clusterings comparison: Variants, properties, normalization and correction for chance. *Journal of Machine Learning Research, 11*, 2837–2854. https://jmlr.org/papers/v11/vinh10a.html

Wang, N. (2016). 中国語話者を対象とする日本漢字音教育のための基礎的研究：日本語能力試験2級漢語を中心として [Basic research for teaching Japanese kanji readings to Chinese speakers: Focusing on JLPT level 2 Sino-Japanese words] [Doctoral dissertation, Osaka University]. https://ir.library.osaka-u.ac.jp/repo/ouka/all/55709/28071_Dissertation.pdf

Wong, B. W. L., Hemelstrand, S., & Inoue, T. (2025). Revisiting the influence of phonological similarity on cognate processing: Evidence from Cantonese-Japanese bilinguals. *Quarterly Journal of Experimental Psychology, 78*(3), 619–637. https://doi.org/10.1177/17470218241242631

Xu, Y., Yoshihara, M., Lupker, S. J., & Nakayama, M. (2026). When and how phonological similarity facilitates logographic cognate processing: An examination with Chinese-Japanese bilinguals. *Journal of Memory and Language, 150*, 104768. https://doi.org/10.1016/j.jml.2026.104768
