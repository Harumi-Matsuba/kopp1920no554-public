# Kopp to Chicherin, radio telegram no. 554 (23 November 1920, SALAMBO 64999): key and partial reading

A Polish intercept of a Berlin–Moscow radio telegram, dispatch 554 from Viktor Kopp to Georgy Chicherin of 23 November 1920, in the Central Military Archive, Warsaw (CAW-WBH), I.301.8.660 part 1. The transposition key was recovered from the ciphertext alone and the text was read. Cyphersolver catalogue item 11175.

**Relation to earlier work.** As of 20 December 2026 no decipherment or plaintext of this telegram was found in the places listed in `docs/PRIOR_CHECK.en.md`. Other SALAMBO telegrams of the same traffic have been partly read by several people in the Cyphersolver repository (nos. 551, 608, 669, 673, and, in an open pull request, no. 560 of the next day, among others); the system, the transliteration conventions and the tools come from that work (`SOURCES.en.md`).

**Status: partial reading.** The key (single columnar transposition, 21 columns) is secure (control: no shuffled column order out of 1,000 scores as high). The reading covers nearly the whole text, but the reception is badly garbled and 113 letters are changed to read it (31 supplied, 54 near confusions in Morse or typed shape, 28 far confusions). Letters inside words, not counting the changed ones: 862/999 (86.3%); letters of words with no changed letter: 351/999 (35.1%). Seven letters are unread (`docs/OPEN.en.md`).

**No person has checked the transcription.** It was made by an AI reader and compared with an independent reading of the images by another AI. Agreement between AI readers is not a substitute for a human check.

## What it says

Part of a report continued from dispatch 553 (it opens «прод[олжение] номера 553» and closes «прод[олжение] след[ует]»).

> Piłsudski has no doubt given up his designs in principle, but the general desire for peace and his political isolation do not allow him to bring out his programme either abroad or at home, and sharp attacks from the other parties on Russian policy have already forced him onto the defensive, as the tone of the whole press concerned shows. Piłsudski is certainly hoping to outwit everyone in future, the Allied powers included, but in fact the conclusion of a final peace is bound to worsen his position considerably further. The last remnants of the Burgfrieden on the part of the National Democrats will disappear. The fate of Upper Silesia will be finally decided no later than the first half of February. The Allied decision imposed by England, to settle the sum and methods of payment of the German reparations only after the Silesian plebiscite, being an attempt to interest France in leaving Silesia to Germany, sharpens the Silesian problem; it is quite out of the question that Poland will not respond [……] unfavourable decision. To be continued.

The Russian text, the raw decryption, the restored text and the translation are in `docs/READING.en.md`.

## System and key

Russian in Latin letters (w = ю, q = ь/ъ, j = ж, c = ц, y = ы, ch = ч, sh = ш, sc = щ, ia = я, x = separator) is written across a table of 21 columns and sent column by column, in the order `4,15,7,16,18,10,8,11,1,5,13,9,12,2,6,14,17,19,0,3,20` (the rank in which each column is sent): single columnar transposition. The last three digits of the indicator 64999 give the length, 999: 47 rows and 18 letters over. The reception has only 974 letters; the missing five groups (25 letters) belong after group 112.

Decryption: `python3 src/decrypt.py --check`. Tests: `python3 -m unittest discover -s tests`. Counts: `python3 src/count.py`. Control: `python3 src/control.py /path/to/marginal.bin` (build the model with the Cyphersolver tools named in `SOURCES.en.md`).

## Figures

| Item | Value |
|---|---|
| Control (1,000 shuffled orders of the same 21 columns, 4-gram score) | none at or above the recovered order (1003.06; best shuffled −426.46) |
| Width scan (15–36 columns) | only width 21 scores positive (0.842; best of any other width −0.14) |
| Letter agreement with independent readings by another reader (OpenAI Codex) | 96.7–98.3% (three readings; the blind reading of the corrected transcription: 957/974 = 98.3%) |
| Spot check of agreed letters (two-way choice on the image, 90 letters) | Codex 89/90, Claude Sonnet 90/90 (10/10 each on the check items); nothing changed |
| Letters inside words (changed letters not counted) | 862/999 (86.3%); words with no changed letter: 351/999 (35.1%) |
| Changed letters | 113 (supplied 31, near 54, far 28) |
| Calibration (period decipherment or printed text) | none (not found) |

Counting rules and caveats: `docs/METHOD.en.md`.

## Use of AI

First transcription, key recovery, reading and documents: Claude (Anthropic's Claude Opus 5 and Opus 5.5). Independent readings (passes 2, 4, 6) and collation readings: OpenAI Codex (codex-cli 0.164.0-alpha.11.1, gpt-6-astra, reasoning effort high). Two-way image judgements: the same Codex and Claude Sonnet. Prior-work check: Claude Opus 5.5 and a separate reader that did not make the reading (Claude Sonnet). People directed the work and decided to publish. No person has compared the images with the transcription or the reading.

## Files

- `data/`: transcription (`ciphertext.txt`; first pass `ciphertext_first.txt`; corrections `transcription_corrections.tsv`), key (`key.json`), decryption (`decryption.txt`), restored text (`restored.txt`, changes in `restorations.tsv`), word division (`words.txt`)
- `src/`: decryption (`decrypt.py`), counts (`count.py`), control (`control.py`)
- `second/`: prompts and results of the independent readings, comparison (`compare.py`), two-way image judgements (`judge/`)
- `docs/`: method (METHOD), reading (READING), open questions (OPEN), prior-work check (PRIOR_CHECK)
- `SOURCES.en.md`: source, pages and tools used. No images are included

## Licence

Code MIT; own documents and data CC BY 4.0 (`LICENSE`).
