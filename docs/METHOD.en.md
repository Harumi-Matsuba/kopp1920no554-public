# Method

## 1. Source
Central Military Archive, Warsaw (Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne), I.301.8.660 part 1, PDF pp. 20–21: a typed copy of a Berlin–Moscow radio telegram intercepted by Division II of the Polish General Staff. The heading gives dispatch 554 from Kopp to Chicherin, 23 November 1920, indicator SALAMBO 64999. Images come from the Internet Archive copy of the PDF the archive published in 2020 (`SOURCES.en.md`).

## 2. Transcription
| Pass | Reader | Input | Use |
|---|---|---|---|
| 1 | Claude (Anthropic) | ten images, each text line cut into a left and a right half | transcription (`data/ciphertext_first.txt`) |
| 2 | OpenAI Codex | the same ten images; no first reading, key or plaintext (`second/PROMPT_lines.md`) | independent reading (`second/reading2.txt`) |
| 3 | OpenAI Codex | 57 disputed or doubtful groups, one group per image, enlarged 3× | collation only (not published) |
| 4 | OpenAI Codex | all 195 groups, one per image, enlarged 3×, in four calls (`second/PROMPT_groups.md`) | independent reading (`second/reading4.txt`) |
| 5 | OpenAI Codex | 32 groups enlarged 4× with contrast enhancement | collation of far confusions only (not published) |
| 6 | OpenAI Codex | after the corrections, all 195 groups one per image, in four calls (`second/PROMPT_groups.md`) | independent reading of the corrected transcription (`second/reading6.txt`) |

- Codex: codex-cli 0.164.0-alpha.11.1, model gpt-6-astra, reasoning effort high, run from an empty folder with only the images and the prompt. The run logs show no command execution or file reads. The first attempt at pass 4 named a model this account cannot use and returned nothing; it was rerun without a model name.
- Passes 2–6 wrote struck-over letters as `[ab]`.
- **No person has checked the transcription against the images.** Agreement between AI readers is not a substitute for a human check.

### Corrections to the transcription (11 groups, `data/transcription_corrections.tsv`)
- Four letters corrected on the enlarged image: group 26 letter 3 n→m, 45/2 v→w, 126/1 x→y, 178/3 n→q.
- Four struck-over letters where the plaintext chooses between the two typed letters: 25/4 (o/v), 34/4 (g/s), 93/5 (t/c), 148/4 (i/t). For group 25 the independent readings give [ov], [no], [no]; the support is weak.
- Three groups with only four letters visible, where the plaintext fixes the position of the unread letter: groups 56, 80, 167.
- 23 disagreements were checked on the image and left unchanged (e.g. group 78 letter 5, cut by a ruled line, cannot be decided between v and w; the first reading's v is kept).

### Agreement with the independent readings (`python3 second/compare.py`)
Letter by letter, first candidate. A four-letter reading of a group with one unread letter is aligned at the unread position.

| Reading | with the first transcription | with the corrected transcription |
|---|---|---|
| pass 2 | 950/974 (97.5%) | 942/974 (96.7%) |
| pass 4 | 951/974 (97.6%) | 953/974 (97.8%) |
| pass 6 | 956/974 (98.2%) | 957/974 (98.3%) |

The corrections were made after looking at passes 2 and 4, so pass 6, read blind after the corrections, gives the independent figure for the corrected transcription (98.3%). The lowest figure is 96.7%.

### Spot check of agreed letters (two-way choice on the image, `second/judge/`)
- 90 letters were drawn at random from the 929 on which the corrected transcription and pass 6 agree; 10 of them were designated in advance as checks that the judge is looking at the image.
- For each letter the judge saw the crop of its group and chose between the transcribed letter and a letter often confused with it (m/n, v/w, i/l, o/a, c/e, …), in random order, without knowing which was transcribed. Ten questions per sheet, nine sheets.
- Judges: OpenAI Codex (same version, model and effort; one sheet per call, nine calls, no command execution) and Claude Sonnet (Anthropic; the same nine sheets).
- Result: Codex chose the transcribed letter in 10/10 checks and 79/80 others; Sonnet in 10/10 and 80/80. The one difference is group 87 letter 4 (transcribed o; Codex chose a, marked "?"; the crop of this group lost its leftmost letter). No letter was rejected by both judges, so nothing was changed.

## 3. System and key
- SALAMBO telegrams are Russian written in Latin letters under single columnar transposition with a different column order for each telegram, as the already-read telegrams of this traffic show (Cyphersolver targets/kopp1920, kopp1920no551 and others). The last three digits of the indicator 64999 give the length, 999.
- The reception has only 974 letters. With the missing 25 letters (five groups) placed tentatively at 16 positions 13 groups apart, column orders were annealed under a 4-gram language model for every width from 15 to 36. Only width 21 gave a positive score (best 0.842); the best of every other width was −0.14.
- The position of the five missing groups was then searched exhaustively at group boundaries (196 single positions and 76,440 two-place splits): all five after group 112 is best (957.0; next 940.7). Sixty-one hill-climbs moving the five groups independently (60 from random starts) did not beat it.
- The annealer and language model are `fit.cpp` and `model.py` from targets/kopp1920no551/frozen/recovery in the Cyphersolver repository (Andrew Beling's published work, commit 77df329), used unchanged. The SHA-256 of the model `marginal.bin` matches the published value, and the same tools were first shown to recover dispatch 551 (376 letters, 22 columns) as a positive control. No plaintext crib was used.
- Key (sending order of the columns): `4,15,7,16,18,10,8,11,1,5,13,9,12,2,6,14,17,19,0,3,20`. Decryption: `python3 src/decrypt.py --check`.

## 4. Control
`python3 src/control.py /path/to/marginal.bin`: the same reception (corrected transcription, the five missing groups at the same place) decrypted under 1,000 random orders of the 21 columns and scored with the same 4-gram model. Recovered order 1003.06; shuffled orders: maximum −426.46, mean −724.95; none at or above the recovered order.

## 5. Reading and restoration
- A dictionary of Russian word forms (the top 120,000 of wordfreq, plus the period spelling -аго and proper names), transliterated with the telegram's conventions, was run over the whole text by a segmenter that tolerates one wrong letter per word. The reader chose the reading from its candidates.
- The 113 changed letters are of three kinds (`data/restorations.tsv`): supplied 31 (25 of them the five missing groups), near 54, far 28. The 37 far confusions found first were traced back to their cipher groups and compared with the image and the independent readings; nine were explained by a struck-over letter or by the position of an unread letter and were corrected in the transcription (§2). The remaining 28 do not appear in any reading and are corrected in the plaintext as errors on the reception itself.
- The 54 near confusions are pairs one element apart in international Morse (m −− / n −·, d −·· / s ···, …) or similar typed shapes (m/n, v/w, c/e, i/l, …), consistent with errors in reception or in typing.

## 6. Search for a second copy
The only way to test the reception's errors other than the image is another copy of the same telegram. The headings (number, date, addressee) of each page of the online PDFs were examined.

| File | Pages | How | Result |
|---|---|---|---|
| I.301.8.660 part 7 | 140/140 | Codex wrote out each page heading | the only 23 November items are dispatch 551 and a list of nos. 556, 561 |
| I.301.8.660 part 6 | 140/140 | pp. 1–35 Codex's headings, pp. 36–140 read by eye | no 554. It contains one telegram taken by two stations (nos. 771, 772) and a garbled telegram sent again (no. 535, January 1921) |
| I.301.8.660 part 5 | 86/140 | pp. 73–140 all; pp. 1–72 18 pages (numeric telegrams of May–June 1921, so the rest were skipped) | no 554. Another copy of no. 575 and requests from Moscow to repeat other numbers |
| I.301.8.660 part 1 | 140/140 | Codex wrote out each page heading | dispatch 554 only on pp. 20–21 (this copy). The 1920 SALAMBO telegrams are on pp. 12–25 and 38–39; no 553 |

In the Cyphersolver catalogue (7,552 items, 20 December 2026), the Berlin telegrams of November–December 1920 are in parts 1, 5, 6 and 7; parts 2, 3, 4 and 8 are 1921.

## 7. Share that reads as words (`python3 src/count.py`)
- Letters inside the words of `data/words.txt` were counted (excluding the 17 separators x and the 7 unread letters).
- Strict (letters of words with no changed letter): 351/999 (35.1%).
- Lenient (letters inside words, not counting the changed letters): 862/999 (86.3%). Every changed letter lies inside a word, so this is also the ceiling for this reception.
- Changed letters are values chosen from context and are not counted in either figure. The 95% usually required to call a reading complete is not reached.

## 8. Calibration
No period decipherment or printed text has been found, so no blind calibration was possible (`docs/PRIOR_CHECK.en.md`).

## 9. Limits
- The transcription is by AI readers; no person has checked it.
- The 113 changes depend on the reading. The 28 far changes and 31 supplied letters have no support from the image.
- The identification of persons and events rests on the text of this telegram alone and has not been compared with other sources.
