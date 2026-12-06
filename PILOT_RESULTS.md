# Pilot: predicting a character's reading across Mandarin, Cantonese and Korean

- Korean words used (pure hanja, same length as the hangul): 17,530. Characters with a Korean reading: 2,672.
- Dropped for no Mandarin reading: 0; no Cantonese reading: 0. **Character set for every cell: 2,672.**
- Korean: 115 characters show more than one reading in the words; 76 have a different most-common reading at the start of a word (initial-sound rule; the non-initial reading is used); 516 occur only word-initially.
- Characters with more than one listed reading: Mandarin 43%, Cantonese 56% (the lists include rare readings). The first listed reading is used.

## Held-out accuracy (10-fold over characters)

Each cell: share of unseen characters whose target reading is guessed right from the source reading. Baseline = always guessing the target's most common value. Compare sources only for the same target.

| Target | Source | onset | rime | whole syllable (no tone) | tone |
|---|---|---|---|---|---|
| **Mandarin** | baseline | 13% | 14% | 1% | 36% |
| Mandarin | from Cantonese | 68% | 66% | 57% | 83% |
| Mandarin | from Korean | 57% | 64% | 42% | 38% |
| **Cantonese** | baseline | 11% | 5% | 1% | 25% |
| Cantonese | from Mandarin | 78% | 55% | 51% | 72% |
| Cantonese | from Korean | 66% | 70% | 49% | 34% |
| **Korean** | baseline | 15% | 8% | 1% |  |
| Korean | from Mandarin | 75% | 47% | 41% |  |
| Korean | from Cantonese | 75% | 60% | 53% |  |

## Strongest rules per pair (all characters; support = characters with that source value)

### Mandarin → Cantonese

| part | source | target | holds for | characters | examples |
|---|---|---|---|---|---|
| onset | f | f | 98% | 104 | 法 發 分 風 費 |
| rime | iou | au | 98% | 51 | 有 流 修 球 休 |
| onset | l | l | 98% | 160 | 力 理 論 立 量 |
| rime | ong | ung | 96% | 82 | 中 動 同 通 公 |
| onset | m | m | 96% | 104 | 民 名 面 美 母 |
| rime | e | o | 18% | 84 | 科 歌 可 和 個 |
| rime | u | ou | 26% | 250 | 無 數 部 務 度 |
| rime | i | i | 28% | 363 | 自 事 義 子 時 |
| rime | eng | ang | 34% | 83 | 層 等 能 燈 登 |
| onset | q | k | 34% | 108 | 期 權 強 曲 球 |

### Mandarin → Korean

| part | source | target | holds for | characters | examples |
|---|---|---|---|---|---|
| onset | s | ㅅ | 96% | 57 | 所 色 送 三 死 |
| rime | ang | ㅏㅇ | 95% | 86 | 場 長 上 防 當 |
| onset | g | ㄱ | 95% | 105 | 國 感 高 公 觀 |
| onset | m | ㅁ | 94% | 104 | 民 名 面 美 母 |
| onset | h | ㅎ | 92% | 130 | 化 會 合 後 海 |
| rime | ie | ㅕㄹ | 16% | 74 | 別 結 列 滅 潔 |
| rime | e | ㅏ | 20% | 84 | 者 車 社 歌 可 |
| rime | uo | ㅏㄱ | 27% | 83 | 作 落 卓 託 錯 |
| rime | v | ㅓ | 27% | 88 | 語 擧 虛 去 魚 |
| rime | eng | ㅡㅇ | 28% | 83 | 層 等 證 症 能 |

### Cantonese → Mandarin

| part | source | target | holds for | characters | examples |
|---|---|---|---|---|---|
| rime | u | u | 100% | 52 | 古 夫 父 護 婦 |
| onset | l | l | 99% | 158 | 力 理 論 立 量 |
| rime | oi | ai | 95% | 43 | 代 海 再 開 愛 |
| rime | i | i | 94% | 109 | 自 事 義 子 時 |
| onset | d | d | 94% | 126 | 的 大 地 動 道 |
| rime | ok | uo | 36% | 53 | 國 作 落 索 託 |
| onset | h | x | 37% | 176 | 學 行 下 血 校 |
| onset | c | ch | 38% | 222 | 出 場 産 車 處 |
| rime | an | en | 43% | 107 | 人 分 身 神 眞 |
| rime | eoi | v | 45% | 87 | 女 擧 虛 具 去 |

### Cantonese → Korean

| part | source | target | holds for | characters | examples |
|---|---|---|---|---|---|
| rime | oi | ㅐ | 98% | 43 | 內 代 海 再 開 |
| onset | m | ㅁ | 96% | 130 | 物 無 文 民 名 |
| onset | g | ㄱ | 95% | 219 | 家 金 感 高 敎 |
| onset | s | ㅅ | 92% | 275 | 性 生 心 所 書 |
| onset | j | ㅇ | 91% | 266 | 人 一 業 用 入 |
| rime | ai | ㅔ | 26% | 104 | 體 制 世 勢 製 |
| rime | yun | ㅝㄴ | 29% | 73 | 權 員 原 院 元 |
| rime | ik | ㅓㄱ | 30% | 76 | 的 席 適 積 敵 |
| rime | eoi | ㅜ | 31% | 87 | 水 具 追 推 需 |
| onset | t | ㅌ | 39% | 105 | 通 退 土 投 統 |

### Korean → Mandarin

| part | source | target | holds for | characters | examples |
|---|---|---|---|---|---|
| onset | ㄹ | l | 98% | 114 | 力 理 論 立 量 |
| rime | ㅛ | iao | 90% | 50 | 敎 料 表 交 要 |
| rime | ㅕㅇ | ing | 85% | 67 | 名 病 形 平 明 |
| rime | ㅣ | i | 83% | 144 | 地 理 期 機 氣 |
| rime | ㅗㄱ | u | 80% | 54 | 服 獨 目 族 木 |
| onset | ㅊ | ch | 26% | 204 | 出 車 處 初 創 |
| rime | ㅏ | i | 28% | 138 | 自 事 子 死 士 |
| rime | ㅏㄱ | uo | 32% | 69 | 作 落 卓 託 錯 |
| rime | ㅜ | ou | 33% | 184 | 手 後 口 受 收 |
| onset | ㅈ | zh | 37% | 330 | 者 主 中 戰 長 |

### Korean → Cantonese

| part | source | target | holds for | characters | examples |
|---|---|---|---|---|---|
| onset | ㄹ | l | 98% | 114 | 力 理 論 立 量 |
| rime | ㅗㅇ | ung | 96% | 79 | 動 同 通 公 工 |
| onset | ㅁ | m | 95% | 131 | 物 無 文 民 名 |
| rime | ㅗㄱ | uk | 93% | 54 | 服 獨 曲 目 族 |
| rime | ㅓㅇ | ing | 82% | 44 | 性 定 成 正 情 |
| rime | ㅏ | aa | 33% | 138 | 家 下 加 價 馬 |
| rime | ㅓ | eoi | 39% | 46 | 擧 虛 去 居 序 |
| rime | ㅐ | oi | 42% | 100 | 內 代 海 再 開 |
| onset | ㅂ | f | 42% | 224 | 法 發 分 費 反 |
| onset | ㅎ | h | 47% | 229 | 學 行 合 下 後 |

