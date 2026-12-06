# Reading rules between each pair of languages

Main set, 1,912 characters. A rule says: characters with this onset (or rime) in the source language most often have that onset (or rime) in the target. The rules here are counted on all characters. RESULTS.md gives the score of the same kind of lookup on characters it has not seen. Per pair: the ten onset rules and ten rime rules that cover the most characters. Examples are the characters used in the most Korean words. Vietnamese rules are provisional.

## Mandarin → Cantonese

**onset**: 24 source values; following the most common rule for each gets 79% of characters right.

| Mandarin onset | Cantonese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| y | j | 88% | 163 | 一 業 用 義 語 | ng 6%, w 5% |
| j | g | 67% | 153 | 家 金 間 機 計 | z 20%, k 7% |
| zh | z | 91% | 137 | 主 中 戰 制 正 | c 7%, s 1% |
| sh | s | 94% | 118 | 生 書 水 事 實 | c 6% |
| x | h | 42% | 118 | 學 行 下 血 校 | s 32%, j 8% |
| l | l | 99% | 114 | 力 理 論 立 料 | n 1% |
| d | d | 95% | 104 | 的 大 地 動 道 | t 4%, ng 1% |
| b | b | 91% | 93 | 不 本 病 部 別 | p 8%, m 1% |
| h | h | 42% | 85 | 合 後 海 號 害 | w 36%, f 20% |
| q | k | 38% | 80 | 期 權 強 曲 球 | c 30%, h 22% |

**rime**: 34 source values; following the most common rule for each gets 48% of characters right.

| Mandarin rime | Cantonese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | i | 29% | 264 | 自 事 義 子 時 | ik 18%, ai 17% |
| u | uk | 22% | 235 | 服 獨 曲 目 族 | ou 21%, yu 20% |
| an | aan | 33% | 122 | 産 萬 山 反 難 | aam 19%, in 12% |
| ao | ou | 62% | 81 | 高 道 老 保 報 | iu 23%, aau 12% |
| e | o | 14% | 77 | 科 歌 可 和 個 | e 14%, ak 12% |
| ang | ong | 55% | 75 | 防 當 方 放 王 | oeng 43%, aang 3% |
| ian | in | 58% | 74 | 年 天 變 先 前 | im 20%, aan 12% |
| ong | ung | 96% | 69 | 中 動 用 同 通 | ing 3%, ang 1% |
| ing | ing | 88% | 66 | 性 名 定 形 平 | ang 6%, eng 5% |
| eng | ing | 38% | 63 | 成 正 證 症 政 | ang 25%, ung 22% |

## Mandarin → Japanese

**onset**: 24 source values; following the most common rule for each gets 56% of characters right.

| Mandarin onset | Japanese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| y | (none) | 47% | 163 | 一 員 意 音 運 | Y 31%, G 16% |
| j | K | 57% | 153 | 家 金 間 機 計 | KY 17%, SH 10% |
| zh | SH | 36% | 137 | 主 職 質 紙 證 | CH 24%, S 18% |
| sh | SH | 48% | 118 | 書 室 式 手 身 | S 29%, J 16% |
| x | K | 32% | 118 | 行 下 形 血 校 | SH 20%, S 17% |
| l | R | 74% | 114 | 理 論 立 落 老 | RY 25%, G 1% |
| d | T | 73% | 104 | 的 大 點 定 度 | D 15%, CH 8% |
| b | H | 73% | 93 | 本 白 變 半 保 | B 19%, F 3% |
| h | K | 78% | 85 | 化 會 海 活 畫 | G 15%, W 5% |
| q | K | 48% | 80 | 期 權 氣 器 勤 | S 18%, KY 15% |

**rime**: 34 source values; following the most common rule for each gets 60% of characters right.

| Mandarin rime | Japanese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | I | 47% | 264 | 自 事 理 期 義 | EI 13%, EKI 11% |
| u | O | 38% | 235 | 書 語 母 處 古 | U 23%, OKU 16% |
| an | AN | 77% | 122 | 感 産 萬 山 反 | EN 20%, ON 2% |
| ao | OU | 94% | 81 | 高 道 老 報 造 | O 2%, AKU 2% |
| e | A | 29% | 77 | 車 社 科 歌 可 | AKU 19%, OKU 12% |
| ang | OU | 100% | 75 | 場 長 上 防 當 |  |
| ian | EN | 84% | 74 | 年 點 天 變 先 | AN 15%, IN 1% |
| ong | OU | 68% | 69 | 動 用 同 公 工 | UU 25%, EI 3% |
| ing | EI | 67% | 66 | 性 名 定 形 平 | OU 33% |
| eng | OU | 67% | 63 | 層 等 證 症 能 | EI 25%, UU 6% |

## Mandarin → Korean

**onset**: 24 source values; following the most common rule for each gets 75% of characters right.

| Mandarin onset | Korean onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| y | ㅇ | 98% | 163 | 一 業 用 義 語 | ㅎ 1%, ㄱ 1% |
| j | ㄱ | 77% | 153 | 家 金 間 機 軍 | ㅈ 15%, ㅊ 5% |
| zh | ㅈ | 73% | 137 | 主 中 戰 長 制 | ㅊ 23%, ㅅ 2% |
| sh | ㅅ | 94% | 118 | 生 書 水 事 實 | ㅈ 2%, ㅊ 2% |
| x | ㅎ | 47% | 118 | 學 行 下 形 血 | ㅅ 44%, ㄱ 8% |
| l | ㄹ | 74% | 114 | 力 理 論 立 料 | ㅇ 19%, ㄴ 7% |
| d | ㄷ | 57% | 104 | 大 動 道 代 度 | ㅈ 24%, ㅌ 12% |
| b | ㅂ | 58% | 93 | 不 本 病 部 別 | ㅍ 42% |
| h | ㅎ | 93% | 85 | 化 會 合 後 海 | ㄱ 6%, ㅁ 1% |
| q | ㄱ | 62% | 80 | 期 權 氣 器 強 | ㅊ 20%, ㅈ 11% |

**rime**: 34 source values; following the most common rule for each gets 44% of characters right.

| Mandarin rime | Korean rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | ㅣ | 31% | 264 | 理 期 機 氣 時 | ㅏ 10%, ㅣㄹ 8% |
| u | ㅗ | 27% | 235 | 度 母 古 初 圖 | ㅜ 24%, ㅗㄱ 16% |
| an | ㅏㄴ | 44% | 122 | 産 萬 山 反 安 | ㅏㅁ 27%, ㅓㄴ 9% |
| ao | ㅗ | 81% | 81 | 高 道 老 保 報 | ㅛ 11%, ㅚ 2% |
| e | ㅐㄱ | 16% | 77 | 色 客 額 策 責 | ㅏ 16%, ㅏㄱ 10% |
| ang | ㅏㅇ | 81% | 75 | 場 長 上 防 當 | ㅑㅇ 12%, ㅘㅇ 4% |
| ian | ㅕㄴ | 39% | 74 | 年 變 現 便 見 | ㅓㄴ 24%, ㅓㅁ 12% |
| ong | ㅗㅇ | 75% | 69 | 動 同 通 公 工 | ㅜㅇ 10%, ㅛㅇ 7% |
| ing | ㅕㅇ | 58% | 66 | 名 病 形 平 明 | ㅓㅇ 30%, ㅡㅇ 8% |
| eng | ㅡㅇ | 30% | 63 | 層 等 證 症 能 | ㅓㅇ 22%, ㅐㅇ 17% |

## Mandarin → Vietnamese

**onset**: 24 source values; following the most common rule for each gets 62% of characters right.

| Mandarin onset | Vietnamese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| y | d | 32% | 163 | 用 藥 演 養 野 | (none) 27%, ng 18% |
| j | k | 43% | 153 | 金 機 計 結 經 | t 19%, gi 19% |
| zh | ch | 50% | 137 | 主 戰 制 正 職 | tr 43%, đ 1% |
| sh | th | 64% | 118 | 書 水 實 室 上 | s 18%, x 6% |
| x | h | 47% | 118 | 學 行 下 形 血 | t 42%, gi 3% |
| l | l | 93% | 114 | 力 理 論 立 料 | r 4%, gi 1% |
| d | đ | 88% | 104 | 的 大 地 動 道 | d 3%, x 2% |
| b | b | 80% | 93 | 不 本 病 部 別 | t 12%, v 5% |
| h | h | 95% | 85 | 化 會 合 後 海 | v 1%, (none) 1% |
| q | kh | 32% | 80 | 氣 器 曲 去 圈 | th 19%, k 19% |

**rime**: 34 source values; following the most common rule for each gets 39% of characters right.

| Mandarin rime | Vietnamese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | i | 30% | 264 | 理 期 氣 子 時 | ê 14%, ich 11% |
| u | ô | 23% | 235 | 無 數 部 度 古 | u 17%, uc 12% |
| an | an | 38% | 122 | 産 萬 反 安 難 | am 25%, iên 7% |
| ao | ao | 63% | 81 | 高 道 老 保 報 | iêu 15%, yêu 6% |
| e | a | 26% | 77 | 車 社 歌 可 野 | ach 17%, ăc 10% |
| ang | ương | 56% | 75 | 場 長 上 當 常 | ang 29%, ong 11% |
| ian | iên | 53% | 74 | 天 變 先 前 現 | iêm 19%, an 9% |
| ong | ông | 45% | 69 | 動 同 通 公 工 | ung 35%, ong 13% |
| ing | inh | 52% | 66 | 性 定 形 平 明 | anh 23%, ênh 11% |
| eng | anh | 29% | 63 | 成 聲 冷 聖 爭 | ăng 21%, inh 16% |

## Cantonese → Mandarin

**onset**: 20 source values; following the most common rule for each gets 68% of characters right.

| Cantonese onset | Mandarin onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| z | zh | 56% | 220 | 主 中 戰 制 正 | z 21%, j 14% |
| s | sh | 56% | 199 | 生 書 水 事 實 | x 19%, s 17% |
| j | y | 73% | 195 | 一 業 用 義 語 | r 14%, x 5% |
| c | ch | 41% | 154 | 出 場 産 車 處 | c 24%, q 16% |
| g | j | 68% | 152 | 家 金 間 機 計 | g 32% |
| h | x | 37% | 131 | 學 行 下 血 校 | h 27%, k 19% |
| l | l | 99% | 114 | 力 理 論 立 料 | n 1% |
| d | d | 96% | 103 | 的 大 地 動 道 | t 3%, zh 1% |
| f | f | 72% | 101 | 法 發 分 風 費 | h 17%, k 8% |
| m | m | 78% | 96 | 民 名 美 母 明 | w 20%, b 1% |

**rime**: 51 source values; following the most common rule for each gets 66% of characters right.

| Cantonese rime | Mandarin rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ou | ao | 48% | 104 | 高 道 老 保 報 | u 48%, uo 2% |
| ing | ing | 64% | 91 | 性 名 定 形 平 | eng 26%, en 3% |
| ung | ong | 77% | 86 | 中 動 用 同 通 | eng 16%, iong 7% |
| au | ou | 71% | 84 | 手 有 後 口 受 | iu 27%, u 1% |
| i | i | 96% | 79 | 自 事 義 子 時 | er 3%, e 1% |
| an | en | 45% | 75 | 人 文 分 身 神 | in 29%, un 25% |
| ai | i | 65% | 71 | 體 制 世 計 禮 | ei 21%, ui 13% |
| ong | ang | 65% | 63 | 防 當 方 放 王 | uang 27%, iang 8% |
| ei | i | 73% | 62 | 理 期 機 氣 器 | ei 26%, e 2% |
| oeng | ang | 55% | 58 | 場 長 上 常 商 | iang 41%, uang 3% |

## Cantonese → Japanese

**onset**: 20 source values; following the most common rule for each gets 54% of characters right.

| Cantonese onset | Japanese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| z | SH | 35% | 220 | 主 自 子 職 進 | S 29%, CH 12% |
| s | SH | 44% | 199 | 心 所 書 色 室 | S 39%, J 12% |
| j | (none) | 35% | 195 | 一 員 意 音 演 | Y 27%, G 12% |
| c | S | 36% | 154 | 産 層 速 創 策 | SH 27%, CH 14% |
| g | K | 80% | 152 | 家 金 感 高 間 | KY 16%, G 4% |
| h | K | 70% | 131 | 行 下 氣 器 海 | KY 16%, G 11% |
| l | R | 75% | 114 | 理 論 立 落 老 | RY 25%, G 1% |
| d | T | 74% | 103 | 的 大 點 定 度 | D 16%, CH 9% |
| f | F | 35% | 101 | 風 服 夫 婦 副 | K 27%, H 26% |
| m | B | 48% | 96 | 文 美 母 賣 木 | M 45%, BY 3% |

**rime**: 51 source values; following the most common rule for each gets 73% of characters right.

| Cantonese rime | Japanese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ou | OU | 46% | 104 | 高 道 老 報 造 | O 39%, U 12% |
| ing | EI | 67% | 91 | 性 名 定 成 形 | OU 31%, IN 2% |
| ung | OU | 69% | 86 | 動 用 同 公 工 | UU 28%, U 2% |
| au | UU | 56% | 84 | 有 流 收 修 球 | OU 29%, U 12% |
| i | I | 96% | 79 | 自 事 義 子 時 | OU 1%, EKI 1% |
| an | IN | 53% | 75 | 人 品 民 新 身 | UN 25%, ON 20% |
| ai | EI | 54% | 71 | 體 制 計 禮 勢 | I 31%, AI 10% |
| ong | OU | 98% | 63 | 防 當 光 方 放 | U 2% |
| ei | I | 100% | 62 | 地 理 期 機 氣 |  |
| oeng | OU | 100% | 58 | 場 長 上 強 相 |  |

## Cantonese → Korean

**onset**: 20 source values; following the most common rule for each gets 74% of characters right.

| Cantonese onset | Korean onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| z | ㅈ | 71% | 220 | 主 中 自 作 戰 | ㅊ 20%, ㅅ 8% |
| s | ㅅ | 95% | 199 | 性 生 心 所 書 | ㅈ 3%, ㅊ 1% |
| j | ㅇ | 92% | 195 | 人 一 業 用 入 | ㅎ 8%, ㄱ 1% |
| c | ㅊ | 49% | 154 | 出 車 層 親 處 | ㅈ 34%, ㅅ 15% |
| g | ㄱ | 97% | 152 | 家 金 感 高 間 | ㅎ 3%, ㅇ 1% |
| h | ㅎ | 56% | 131 | 學 行 合 下 後 | ㄱ 40%, ㅇ 2% |
| l | ㄹ | 74% | 114 | 力 理 論 立 料 | ㅇ 19%, ㄴ 7% |
| d | ㄷ | 57% | 103 | 大 動 道 代 度 | ㅈ 24%, ㅌ 13% |
| f | ㅂ | 65% | 101 | 法 發 分 費 反 | ㅎ 19%, ㅍ 7% |
| m | ㅁ | 97% | 96 | 物 無 文 民 名 | ㅂ 1%, ㄱ 1% |

**rime**: 51 source values; following the most common rule for each gets 59% of characters right.

| Cantonese rime | Korean rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ou | ㅗ | 85% | 104 | 高 道 度 母 老 | ㅜ 11%, ㅚ 3% |
| ing | ㅕㅇ | 42% | 91 | 名 形 平 明 經 | ㅓㅇ 37%, ㅡㅇ 16% |
| ung | ㅗㅇ | 72% | 86 | 動 同 通 公 工 | ㅜㅇ 16%, ㅠㅇ 6% |
| au | ㅜ | 77% | 84 | 手 後 口 受 收 | ㅠ 18%, ㅗ 4% |
| i | ㅣ | 54% | 79 | 時 紙 視 之 治 | ㅏ 30%, ㅢ 11% |
| an | ㅣㄴ | 39% | 75 | 人 民 新 身 神 | ㅜㄴ 28%, ㅡㄴ 13% |
| ai | ㅔ | 30% | 71 | 體 制 世 勢 製 | ㅖ 24%, ㅟ 21% |
| ong | ㅏㅇ | 83% | 63 | 防 當 方 放 狀 | ㅘㅇ 17% |
| ei | ㅣ | 87% | 62 | 地 理 期 機 氣 | ㅢ 8%, ㅏ 3% |
| oeng | ㅏㅇ | 66% | 58 | 場 長 上 強 相 | ㅑㅇ 34% |

## Cantonese → Vietnamese

**onset**: 20 source values; following the most common rule for each gets 55% of characters right.

| Cantonese onset | Vietnamese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| z | t | 40% | 220 | 自 作 子 再 進 | ch 30%, tr 25% |
| s | th | 42% | 199 | 書 水 實 室 上 | t 33%, s 14% |
| j | d | 27% | 195 | 用 藥 演 養 野 | (none) 23%, nh 15% |
| c | th | 23% | 154 | 親 次 草 設 參 | t 21%, tr 18% |
| g | k | 64% | 152 | 金 感 高 機 公 | gi 19%, qu 7% |
| h | h | 62% | 131 | 學 行 合 下 後 | kh 29%, x 4% |
| l | l | 93% | 114 | 力 理 論 立 料 | r 4%, gi 1% |
| d | đ | 88% | 103 | 的 大 地 動 道 | d 3%, tr 3% |
| f | ph | 62% | 101 | 法 發 分 風 費 | h 20%, kh 8% |
| m | m | 73% | 96 | 美 母 明 門 命 | v 19%, d 4% |

**rime**: 51 source values; following the most common rule for each gets 57% of characters right.

| Cantonese rime | Vietnamese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ou | ao | 41% | 104 | 高 道 老 保 報 | ô 38%, o 7% |
| ing | inh | 47% | 91 | 性 定 形 正 平 | anh 22%, ưng 9% |
| ung | ông | 43% | 86 | 動 同 通 公 工 | ung 37%, ong 16% |
| au | âu | 35% | 84 | 後 口 頭 投 球 | u 30%, ưu 21% |
| i | i | 62% | 79 | 子 時 紙 視 士 | ư 20%, y 6% |
| an | ân | 76% | 75 | 人 民 分 新 軍 | ôn 8%, ăn 5% |
| ai | ê | 52% | 71 | 體 制 世 計 禮 | i 11%, uy 10% |
| ong | ang | 54% | 63 | 光 狀 創 裝 講 | ương 19%, ong 13% |
| ei | i | 68% | 62 | 理 期 氣 器 美 | ơ 10%, ơi 5% |
| oeng | ương | 93% | 58 | 場 長 上 相 常 | ang 3%, ưng 2% |

## Japanese → Mandarin

**onset**: 26 source values; following the most common rule for each gets 44% of characters right.

| Japanese onset | Mandarin onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| K | j | 25% | 343 | 家 金 間 機 計 | g 19%, h 19% |
| SH | sh | 28% | 206 | 書 室 式 手 身 | zh 24%, x 12% |
| S | sh | 17% | 200 | 生 水 數 世 山 | c 14%, z 13% |
| T | d | 50% | 152 | 的 大 點 定 度 | t 34%, zh 7% |
| H | b | 50% | 135 | 本 白 變 半 保 | p 30%, f 19% |
| (none) | y | 68% | 111 | 一 員 意 音 運 | w 19%, (none) 9% |
| B | m | 43% | 86 | 美 母 賣 木 馬 | b 21%, f 14% |
| R | l | 99% | 85 | 理 論 立 落 老 | n 1% |
| J | sh | 24% | 79 | 事 實 上 時 術 | zh 18%, r 16% |
| G | y | 33% | 78 | 義 語 言 原 月 | h 17%, j 12% |

**rime**: 28 source values; following the most common rule for each gets 48% of characters right.

| Japanese rime | Mandarin rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| OU | ao | 18% | 417 | 高 道 老 報 造 | ang 18%, ong 11% |
| I | i | 74% | 167 | 自 事 理 期 義 | ei 17%, ui 4% |
| AN | an | 72% | 131 | 感 産 萬 山 反 | uan 18%, ian 8% |
| EN | ian | 50% | 124 | 年 點 天 變 先 | uan 29%, an 20% |
| O | u | 82% | 110 | 書 語 母 處 古 | ü 4%, ou 3% |
| EI | ing | 41% | 108 | 性 名 定 形 平 | i 32%, eng 15% |
| UU | ou | 24% | 100 | 有 收 遊 友 由 | iu 23%, ong 17% |
| AI | ai | 43% | 98 | 外 代 海 再 開 | ei 15%, ui 15% |
| A | e | 23% | 95 | 車 社 科 歌 可 | uo 21%, a 18% |
| IN | in | 52% | 83 | 金 心 品 民 新 | en 36%, un 7% |

## Japanese → Cantonese

**onset**: 26 source values; following the most common rule for each gets 50% of characters right.

| Japanese onset | Cantonese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| K | g | 35% | 343 | 家 金 感 高 間 | h 27%, k 10% |
| SH | s | 42% | 206 | 心 所 書 色 室 | z 37%, c 20% |
| S | s | 38% | 200 | 性 生 水 數 成 | z 32%, c 28% |
| T | d | 50% | 152 | 的 大 點 定 度 | t 34%, z 9% |
| H | b | 50% | 135 | 品 本 白 變 半 | p 30%, f 19% |
| (none) | j | 62% | 111 | 一 員 意 音 演 | w 24%, (none) 12% |
| B | m | 53% | 86 | 文 美 母 賣 木 | b 17%, f 15% |
| R | l | 100% | 85 | 理 論 立 落 老 |  |
| J | s | 30% | 79 | 事 實 上 時 術 | z 27%, j 18% |
| G | j | 29% | 78 | 義 語 言 原 月 | ng 22%, h 19% |

**rime**: 28 source values; following the most common rule for each gets 40% of characters right.

| Japanese rime | Cantonese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| OU | ong | 15% | 417 | 防 當 光 方 放 | ung 14%, oeng 14% |
| I | i | 46% | 167 | 自 事 義 子 時 | ei 37%, ai 13% |
| AN | aan | 37% | 131 | 間 産 萬 山 反 | aam 19%, un 17% |
| EN | in | 44% | 124 | 年 戰 言 天 變 | yun 29%, im 19% |
| O | ou | 37% | 110 | 母 保 圖 路 土 | yu 20%, u 15% |
| EI | ing | 56% | 108 | 性 名 定 成 形 | ai 35%, ang 3% |
| UU | au | 47% | 100 | 有 流 收 修 球 | ung 24%, ap 12% |
| AI | aai | 32% | 98 | 大 解 界 賣 帶 | oi 27%, ui 22% |
| A | o | 40% | 95 | 多 過 科 歌 破 | aa 36%, e 17% |
| IN | an | 48% | 83 | 人 品 民 新 身 | am 31%, eon 12% |

## Japanese → Korean

**onset**: 26 source values; following the most common rule for each gets 61% of characters right.

| Japanese onset | Korean onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| K | ㄱ | 67% | 343 | 國 家 金 感 高 | ㅎ 31%, ㅇ 1% |
| SH | ㅅ | 52% | 206 | 心 所 書 色 室 | ㅈ 30%, ㅊ 17% |
| S | ㅅ | 41% | 200 | 性 生 水 産 數 | ㅈ 31%, ㅊ 26% |
| T | ㄷ | 42% | 152 | 大 度 多 對 當 | ㅌ 24%, ㅈ 23% |
| H | ㅂ | 56% | 135 | 法 發 本 費 反 | ㅍ 44% |
| (none) | ㅇ | 99% | 111 | 一 員 意 音 運 | ㅅ 1% |
| B | ㅁ | 55% | 86 | 文 美 母 賣 木 | ㅂ 37%, ㅍ 7% |
| R | ㄹ | 73% | 85 | 理 論 立 落 老 | ㅇ 18%, ㄴ 9% |
| J | ㅅ | 37% | 79 | 事 實 上 時 術 | ㅈ 33%, ㅇ 18% |
| G | ㅇ | 53% | 78 | 外 義 語 言 樂 | ㅎ 24%, ㄱ 23% |

**rime**: 28 source values; following the most common rule for each gets 46% of characters right.

| Japanese rime | Korean rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| OU | ㅏㅇ | 21% | 417 | 場 長 上 防 當 | ㅗ 19%, ㅗㅇ 12% |
| I | ㅣ | 60% | 167 | 地 理 期 機 氣 | ㅏ 17%, ㅟ 8% |
| AN | ㅏㄴ | 51% | 131 | 間 産 萬 山 反 | ㅏㅁ 27%, ㅘㄴ 14% |
| EN | ㅕㄴ | 32% | 124 | 年 變 現 便 演 | ㅓㄴ 31%, ㅝㄴ 12% |
| O | ㅗ | 58% | 110 | 所 母 保 古 初 | ㅓ 22%, ㅕ 6% |
| EI | ㅕㅇ | 31% | 108 | 名 形 平 明 經 | ㅓㅇ 28%, ㅔ 14% |
| UU | ㅜ | 44% | 100 | 數 收 修 球 住 | ㅠ 15%, ㅜㅇ 11% |
| AI | ㅐ | 62% | 98 | 大 代 海 再 開 | ㅚ 20%, ㅔ 5% |
| A | ㅏ | 66% | 95 | 家 下 車 多 社 | ㅘ 20%, ㅑ 5% |
| IN | ㅣㄴ | 43% | 83 | 人 民 新 身 信 | ㅣㅁ 17%, ㅡㅁ 12% |

## Japanese → Vietnamese

**onset**: 26 source values; following the most common rule for each gets 48% of characters right.

| Japanese onset | Vietnamese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| K | h | 30% | 343 | 化 行 會 下 形 | k 25%, kh 16% |
| SH | th | 28% | 206 | 書 室 式 手 身 | t 28%, ch 24% |
| S | t | 44% | 200 | 性 作 再 送 三 | th 19%, s 14% |
| T | đ | 62% | 152 | 的 大 點 定 度 | th 16%, tr 12% |
| H | b | 56% | 135 | 本 平 白 變 半 | ph 29%, t 8% |
| (none) | (none) | 47% | 111 | 意 音 惡 安 案 | v 28%, d 16% |
| B | m | 42% | 86 | 美 母 賣 木 馬 | b 26%, v 15% |
| R | l | 91% | 85 | 理 論 立 落 老 | r 5%, gi 1% |
| J | th | 28% | 79 | 實 上 時 術 常 | tr 19%, nh 18% |
| G | ng | 45% | 78 | 外 義 語 言 原 | h 23%, k 8% |

**rime**: 28 source values; following the most common rule for each gets 40% of characters right.

| Japanese rime | Vietnamese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| OU | ương | 16% | 417 | 場 長 上 當 相 | ao 14%, iêu 9% |
| I | i | 61% | 167 | 理 期 氣 子 時 | ư 10%, y 5% |
| AN | an | 45% | 131 | 間 産 觀 萬 官 | am 24%, oan 12% |
| EN | iên | 40% | 124 | 戰 天 變 先 前 | uyên 19%, iêm 16% |
| O | ô | 42% | 110 | 古 圖 路 土 護 | ư 22%, o 9% |
| EI | inh | 36% | 108 | 性 生 定 形 正 | ê 27%, anh 16% |
| UU | u | 28% | 100 | 收 修 住 遊 乳 | ưu 15%, ung 14% |
| AI | ai | 44% | 98 | 大 代 海 再 開 | ôi 21%, oai 7% |
| A | a | 66% | 95 | 家 下 車 多 過 | oa 18%, ai 6% |
| IN | ân | 52% | 83 | 人 民 新 身 神 | âm 25%, iên 5% |

## Korean → Mandarin

**onset**: 16 source values; following the most common rule for each gets 52% of characters right.

| Korean onset | Mandarin onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㄱ | j | 40% | 296 | 家 金 間 機 軍 | g 24%, q 17% |
| ㅇ | y | 58% | 275 | 一 業 用 義 語 | w 12%, r 10% |
| ㅈ | zh | 40% | 249 | 主 中 戰 長 制 | z 17%, d 10% |
| ㅅ | sh | 48% | 230 | 生 書 水 事 實 | x 23%, s 18% |
| ㅎ | h | 53% | 149 | 化 會 合 後 海 | x 37%, k 3% |
| ㅂ | f | 45% | 145 | 法 發 分 費 反 | b 37%, p 18% |
| ㅊ | ch | 28% | 136 | 出 車 處 初 創 | zh 23%, c 16% |
| ㅁ | m | 77% | 96 | 民 名 美 母 明 | w 20%, d 1% |
| ㄷ | d | 68% | 87 | 大 動 道 代 度 | t 30%, zh 1% |
| ㄹ | l | 99% | 85 | 力 理 論 立 料 | n 1% |

**rime**: 75 source values; following the most common rule for each gets 62% of characters right.

| Korean rime | Mandarin rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㅗ | ao | 43% | 153 | 高 道 老 保 報 | u 42%, iao 9% |
| ㅜ | u | 42% | 137 | 無 主 數 部 務 | ou 35%, iu 12% |
| ㅣ | i | 81% | 102 | 理 期 機 氣 時 | ei 16%, er 2% |
| ㅏ | i | 29% | 94 | 自 事 子 死 士 | a 21%, e 13% |
| ㅏㅇ | ang | 68% | 90 | 場 長 上 防 當 | iang 20%, uang 12% |
| ㅏㄴ | an | 74% | 73 | 産 萬 山 反 安 | uan 11%, ian 11% |
| ㅐ | ai | 63% | 70 | 代 海 再 開 來 | ei 20%, ie 6% |
| ㅗㅇ | ong | 83% | 63 | 動 同 通 公 工 | eng 16%, ang 2% |
| ㅕㅇ | ing | 84% | 45 | 名 病 形 平 明 | eng 7%, iong 4% |
| ㅓㄴ | ian | 41% | 44 | 天 先 前 建 千 | uan 32%, an 25% |

## Korean → Cantonese

**onset**: 16 source values; following the most common rule for each gets 64% of characters right.

| Korean onset | Cantonese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㄱ | g | 50% | 296 | 家 金 感 高 間 | h 18%, k 17% |
| ㅇ | j | 65% | 275 | 人 一 業 用 入 | w 11%, l 8% |
| ㅈ | z | 63% | 249 | 主 中 自 作 戰 | c 21%, d 10% |
| ㅅ | s | 82% | 230 | 性 生 心 所 書 | c 10%, z 7% |
| ㅎ | h | 50% | 149 | 學 行 合 下 後 | w 20%, f 13% |
| ㅂ | f | 46% | 145 | 法 發 分 費 反 | b 35%, p 19% |
| ㅊ | c | 56% | 136 | 出 車 層 親 處 | z 32%, t 6% |
| ㅁ | m | 97% | 96 | 物 無 文 民 名 | ng 1%, f 1% |
| ㄷ | d | 68% | 87 | 大 動 道 代 度 | t 29%, c 2% |
| ㄹ | l | 99% | 85 | 力 理 論 立 料 | n 1% |

**rime**: 75 source values; following the most common rule for each gets 65% of characters right.

| Korean rime | Cantonese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㅗ | ou | 58% | 153 | 高 道 度 母 老 | iu 15%, u 12% |
| ㅜ | au | 47% | 137 | 手 後 口 受 收 | eoi 17%, yu 15% |
| ㅣ | ei | 53% | 102 | 地 理 期 機 氣 | i 42%, ai 3% |
| ㅏ | aa | 31% | 94 | 家 下 加 價 馬 | i 26%, o 24% |
| ㅏㅇ | ong | 58% | 90 | 防 當 方 放 狀 | oeng 42% |
| ㅏㄴ | aan | 59% | 73 | 間 産 萬 山 反 | un 14%, on 14% |
| ㅐ | oi | 39% | 70 | 代 海 再 開 來 | aai 33%, ui 20% |
| ㅗㅇ | ung | 98% | 63 | 動 同 通 公 工 | aang 2% |
| ㅕㅇ | ing | 84% | 45 | 名 形 平 明 經 | ang 7%, eng 4% |
| ㅓㄴ | in | 59% | 44 | 戰 言 天 先 前 | yun 30%, aan 9% |

## Korean → Japanese

**onset**: 16 source values; following the most common rule for each gets 54% of characters right.

| Korean onset | Japanese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㄱ | K | 78% | 296 | 國 家 金 感 高 | KY 15%, G 6% |
| ㅇ | (none) | 40% | 275 | 一 員 意 音 運 | Y 21%, G 15% |
| ㅈ | S | 25% | 249 | 作 戰 制 正 再 | SH 24%, CH 17% |
| ㅅ | SH | 47% | 230 | 心 所 書 色 室 | S 36%, J 13% |
| ㅎ | K | 71% | 149 | 化 行 會 下 形 | G 13%, KY 12% |
| ㅂ | H | 52% | 145 | 法 發 本 費 反 | F 24%, B 22% |
| ㅊ | S | 38% | 136 | 層 總 最 創 策 | SH 26%, CH 14% |
| ㅁ | B | 49% | 96 | 文 美 母 賣 木 | M 46%, BY 3% |
| ㄷ | T | 74% | 87 | 大 度 多 對 當 | D 22%, CH 3% |
| ㄹ | R | 73% | 85 | 理 論 立 落 老 | RY 27% |

**rime**: 75 source values; following the most common rule for each gets 77% of characters right.

| Korean rime | Japanese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㅗ | OU | 52% | 153 | 高 道 小 老 調 | O 42%, U 5% |
| ㅜ | U | 37% | 137 | 無 主 手 部 務 | UU 32%, OU 16% |
| ㅣ | I | 98% | 102 | 地 理 期 機 氣 | E 1%, EI 1% |
| ㅏ | A | 67% | 94 | 家 下 車 多 社 | I 30%, AKU 1% |
| ㅏㅇ | OU | 99% | 90 | 場 長 上 防 當 | U 1% |
| ㅏㄴ | AN | 92% | 73 | 間 産 萬 山 反 | ON 4%, EN 4% |
| ㅐ | AI | 87% | 70 | 大 代 海 再 開 | A 6%, I 3% |
| ㅗㅇ | OU | 83% | 63 | 動 同 公 工 送 | UU 14%, U 3% |
| ㅕㅇ | EI | 73% | 45 | 名 形 平 明 經 | OU 27% |
| ㅓㄴ | EN | 89% | 44 | 戰 言 天 先 全 | AN 9%, IN 2% |

## Korean → Vietnamese

**onset**: 16 source values; following the most common rule for each gets 48% of characters right.

| Korean onset | Vietnamese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㄱ | k | 42% | 296 | 金 感 高 期 機 | kh 22%, qu 14% |
| ㅇ | (none) | 25% | 275 | 意 音 惡 安 案 | d 20%, ng 17% |
| ㅈ | t | 32% | 249 | 自 作 子 再 進 | ch 25%, tr 22% |
| ㅅ | t | 39% | 230 | 性 心 新 小 信 | th 38%, s 13% |
| ㅎ | h | 85% | 149 | 學 化 行 會 合 | k 3%, gi 2% |
| ㅂ | ph | 46% | 145 | 法 發 分 費 反 | b 43%, t 6% |
| ㅊ | th | 25% | 136 | 體 天 親 鐵 次 | tr 18%, s 17% |
| ㅁ | m | 73% | 96 | 美 母 明 門 命 | v 20%, d 4% |
| ㄷ | đ | 87% | 87 | 大 動 同 道 代 | tr 3%, ch 2% |
| ㄹ | l | 93% | 85 | 力 理 論 立 料 | r 4%, gi 1% |

**rime**: 75 source values; following the most common rule for each gets 57% of characters right.

| Korean rime | Vietnamese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| ㅗ | ô | 33% | 153 | 度 古 圖 路 土 | ao 31%, iêu 14% |
| ㅜ | u | 38% | 137 | 手 務 受 夫 收 | âu 23%, o 9% |
| ㅣ | i | 78% | 102 | 理 期 氣 時 費 | ơ 5%, ê 4% |
| ㅏ | a | 57% | 94 | 家 下 車 多 社 | ư 18%, i 5% |
| ㅏㅇ | ương | 50% | 90 | 場 長 上 當 相 | ang 36%, ong 10% |
| ㅏㄴ | an | 71% | 73 | 間 産 萬 反 安 | oan 11%, ân 5% |
| ㅐ | ai | 61% | 70 | 大 代 海 再 開 | ôi 14%, uôi 6% |
| ㅗㅇ | ông | 59% | 63 | 動 同 通 公 工 | ung 25%, ong 11% |
| ㅕㅇ | anh | 38% | 45 | 名 景 領 境 映 | inh 33%, ênh 16% |
| ㅓㄴ | iên | 57% | 44 | 戰 天 先 前 建 | uyên 23%, oan 5% |

## Vietnamese → Mandarin

**onset**: 24 source values; following the most common rule for each gets 60% of characters right.

| Vietnamese onset | Mandarin onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| t | x | 25% | 198 | 性 心 新 小 信 | z 23%, s 18% |
| th | sh | 47% | 158 | 書 水 實 室 上 | t 20%, c 10% |
| h | h | 55% | 147 | 化 會 合 後 海 | x 38%, y 3% |
| đ | d | 69% | 132 | 的 大 地 動 道 | t 28%, zh 2% |
| k | j | 52% | 128 | 金 機 計 結 經 | g 34%, q 12% |
| b | b | 68% | 109 | 不 本 病 部 別 | p 27%, f 6% |
| l | l | 97% | 109 | 力 理 論 立 料 | sh 2%, n 1% |
| tr | zh | 66% | 89 | 中 長 重 治 狀 | ch 24%, c 3% |
| ph | f | 71% | 89 | 法 發 分 風 費 | p 25%, b 2% |
| ch | zh | 87% | 78 | 主 戰 制 正 職 | ch 3%, x 3% |

**rime**: 123 source values; following the most common rule for each gets 67% of characters right.

| Vietnamese rime | Mandarin rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | i | 77% | 104 | 理 期 氣 子 時 | ei 18%, er 2% |
| a | e | 28% | 71 | 車 社 歌 可 野 | a 23%, ia 13% |
| ương | ang | 63% | 67 | 場 長 上 當 常 | iang 33%, uang 3% |
| u | u | 62% | 63 | 務 夫 婦 住 具 | ou 29%, iu 10% |
| ân | en | 44% | 63 | 人 分 身 神 陣 | in 40%, un 14% |
| an | an | 74% | 62 | 産 萬 反 安 難 | uan 13%, ian 11% |
| ao | ao | 84% | 61 | 高 道 老 保 報 | iao 10%, ou 3% |
| ô | u | 92% | 59 | 無 數 部 度 古 | uo 3%, ou 3% |
| iên | ian | 70% | 56 | 天 變 先 前 現 | an 16%, uan 12% |
| ai | ai | 72% | 54 | 代 海 再 開 來 | a 9%, ie 7% |

## Vietnamese → Cantonese

**onset**: 24 source values; following the most common rule for each gets 64% of characters right.

| Vietnamese onset | Cantonese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| t | z | 44% | 198 | 自 作 子 再 進 | s 33%, c 16% |
| th | s | 53% | 158 | 書 水 實 室 上 | c 23%, t 21% |
| h | h | 55% | 147 | 學 行 合 下 後 | w 18%, f 14% |
| đ | d | 69% | 132 | 的 大 地 動 道 | t 28%, z 2% |
| k | g | 76% | 128 | 金 感 高 機 公 | k 21%, gw 2% |
| b | b | 65% | 109 | 不 本 病 部 別 | p 28%, f 6% |
| l | l | 97% | 109 | 力 理 論 立 料 | c 1%, s 1% |
| tr | z | 63% | 89 | 中 治 狀 知 裝 | c 30%, d 3% |
| ph | f | 71% | 89 | 法 發 分 風 費 | p 24%, b 3% |
| ch | z | 83% | 78 | 主 戰 制 正 職 | c 9%, s 3% |

**rime**: 123 source values; following the most common rule for each gets 68% of characters right.

| Vietnamese rime | Cantonese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | i | 47% | 104 | 子 時 紙 視 士 | ei 40%, ai 8% |
| a | aa | 38% | 71 | 家 下 加 價 馬 | o 31%, e 24% |
| ương | oeng | 81% | 67 | 場 長 上 相 常 | ong 18%, ung 1% |
| u | au | 40% | 63 | 手 受 收 修 守 | yu 22%, u 14% |
| ân | an | 90% | 63 | 人 民 分 新 軍 | eon 6%, un 2% |
| an | aan | 58% | 62 | 間 産 萬 反 難 | un 26%, on 16% |
| ao | ou | 70% | 61 | 高 道 老 保 報 | aau 20%, au 3% |
| ô | ou | 66% | 59 | 無 數 部 度 圖 | u 31%, au 2% |
| iên | in | 82% | 56 | 戰 天 變 先 前 | yun 12%, un 2% |
| ai | aai | 43% | 54 | 大 解 派 賣 帶 | oi 43%, aa 6% |

## Vietnamese → Japanese

**onset**: 24 source values; following the most common rule for each gets 58% of characters right.

| Vietnamese onset | Japanese onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| t | S | 44% | 198 | 性 作 再 送 三 | SH 29%, Z 12% |
| th | SH | 37% | 158 | 書 室 式 手 身 | S 24%, T 16% |
| h | K | 69% | 147 | 化 行 會 下 形 | G 12%, KY 10% |
| đ | T | 71% | 132 | 的 大 點 定 度 | D 17%, CH 8% |
| k | K | 68% | 128 | 金 感 高 期 機 | KY 27%, G 5% |
| b | H | 70% | 109 | 本 平 白 變 半 | B 20%, F 5% |
| l | R | 71% | 109 | 理 論 立 落 老 | RY 27%, S 1% |
| tr | CH | 40% | 89 | 中 長 重 知 徵 | T 20%, J 17% |
| ph | H | 44% | 89 | 法 品 發 費 反 | F 39%, B 12% |
| ch | SH | 64% | 78 | 主 職 質 紙 證 | S 15%, J 6% |

**rime**: 123 source values; following the most common rule for each gets 78% of characters right.

| Vietnamese rime | Japanese rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | I | 98% | 104 | 理 期 氣 子 時 | IKI 1%, E 1% |
| a | A | 89% | 71 | 家 下 車 多 過 | AKU 6%, O 3% |
| ương | OU | 100% | 67 | 場 長 上 當 相 |  |
| u | U | 52% | 63 | 手 務 受 夫 婦 | UU 44%, O 3% |
| ân | IN | 68% | 63 | 人 民 新 身 神 | UN 24%, ON 6% |
| an | AN | 95% | 62 | 間 産 觀 萬 官 | EN 3%, ON 2% |
| ao | OU | 93% | 61 | 高 道 老 報 交 | O 2%, EN 2% |
| ô | O | 78% | 59 | 古 圖 路 土 護 | U 14%, UU 3% |
| iên | EN | 89% | 56 | 戰 天 變 先 前 | IN 7%, AN 4% |
| ai | AI | 80% | 54 | 大 代 海 再 開 | A 11%, I 6% |

## Vietnamese → Korean

**onset**: 24 source values; following the most common rule for each gets 71% of characters right.

| Vietnamese onset | Korean onset | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| t | ㅅ | 45% | 198 | 性 心 新 小 信 | ㅈ 40%, ㅊ 8% |
| th | ㅅ | 55% | 158 | 書 水 實 室 上 | ㅊ 22%, ㅌ 16% |
| h | ㅎ | 86% | 147 | 學 化 行 會 合 | ㄱ 7%, ㅇ 4% |
| đ | ㄷ | 58% | 132 | 大 動 同 道 代 | ㅈ 27%, ㅌ 11% |
| k | ㄱ | 96% | 128 | 金 感 高 期 機 | ㅎ 3%, ㅅ 1% |
| b | ㅂ | 58% | 109 | 不 本 病 部 別 | ㅍ 42% |
| l | ㄹ | 72% | 109 | 力 理 論 立 料 | ㅇ 19%, ㄴ 6% |
| tr | ㅈ | 63% | 89 | 中 場 長 重 傳 | ㅊ 28%, ㅌ 3% |
| ph | ㅂ | 74% | 89 | 法 發 分 費 反 | ㅍ 24%, ㅅ 2% |
| ch | ㅈ | 81% | 78 | 主 戰 制 正 職 | ㅊ 9%, ㅅ 5% |

**rime**: 123 source values; following the most common rule for each gets 64% of characters right.

| Vietnamese rime | Korean rime | holds for | characters | examples | next most common |
|---|---|---|---|---|---|
| i | ㅣ | 77% | 104 | 理 期 氣 時 費 | ㅢ 7%, ㅏ 5% |
| a | ㅏ | 76% | 71 | 家 下 車 多 社 | ㅑ 7%, ㅘ 7% |
| ương | ㅏㅇ | 67% | 67 | 場 長 上 當 相 | ㅑㅇ 28%, ㅘㅇ 3% |
| u | ㅜ | 83% | 63 | 手 務 受 夫 收 | ㅟ 8%, ㅠ 6% |
| ân | ㅣㄴ | 52% | 63 | 人 民 新 身 神 | ㅜㄴ 25%, ㅡㄴ 13% |
| an | ㅏㄴ | 84% | 62 | 間 産 萬 反 安 | ㅘㄴ 13%, ㅗㄴ 2% |
| ao | ㅗ | 79% | 61 | 高 道 老 保 報 | ㅛ 11%, ㅚ 3% |
| ô | ㅗ | 86% | 59 | 度 古 圖 路 土 | ㅜ 10%, ㅛ 2% |
| iên | ㅓㄴ | 45% | 56 | 戰 天 先 前 建 | ㅕㄴ 41%, ㅝㄴ 12% |
| ai | ㅐ | 80% | 54 | 大 代 海 再 開 | ㅏ 9%, ㅏㄹ 4% |

