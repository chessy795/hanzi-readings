# Extra checks (main set, 1,912 characters)

## 1. Information a source gives about the target syllable, adjusted for chance (no model, no tone)

Adjusted share = (I - E) / (H(target) - E), where I is the mutual information in bits and E its mean when the source syllables are shuffled over the characters (200 shuffles). Shuffling keeps each source’s number of distinct syllables, so sources with many syllables get no credit for it. Shares are of above-chance target uncertainty. Higher = better guide; cells show adjusted share (I, E in bits).

| target | H(target) | from Mandarin | from Cantonese | from Japanese | from Korean | from Vietnamese |
|---|---|---|---|---|---|---|
| Mandarin | 8.03 | – | 0.67 (7.23, 5.62) | 0.37 (5.81, 4.52) | 0.52 (6.75, 5.37) | 0.64 (7.48, 6.50) |
| Cantonese | 8.46 | 0.57 (7.23, 5.62) | – | 0.37 (6.24, 4.93) | 0.56 (7.28, 5.79) | 0.62 (7.87, 6.93) |
| Japanese | 7.32 | 0.46 (5.81, 4.52) | 0.55 (6.24, 4.93) | – | 0.58 (6.22, 4.69) | 0.61 (6.73, 5.80) |
| Korean | 8.20 | 0.49 (6.75, 5.37) | 0.62 (7.28, 5.79) | 0.44 (6.22, 4.69) | – | 0.68 (7.71, 6.67) |
| Vietnamese | 9.36 | 0.34 (7.48, 6.50) | 0.39 (7.87, 6.93) | 0.26 (6.73, 5.80) | 0.39 (7.71, 6.67) | – |

## 2. Whole-syllable accuracy weighted by KRDict word count (Japanese and Vietnamese use the same Korean counts)

Each character counts once per occurrence in an eligible KRDict headword (38,948 occurrences; median 8 per character).

| target | source | unweighted | weighted |
|---|---|---|---|
| Korean | Mandarin | 40.2% | 38.7% |
| Korean | Cantonese | 51.1% | 51.9% |
| Japanese | Mandarin | 40.6% | 36.8% |
| Japanese | Cantonese | 49.4% | 47.8% |
| Vietnamese | Mandarin | 30.5% | 32.7% |
| Vietnamese | Cantonese | 34.9% | 37.8% |
