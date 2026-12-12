# La Buse cryptogram: symbol-by-symbol reading and hidden-message tests

Code, data and results behind the report *The La Buse cryptogram: a symbol-by-symbol reading and tests for a hidden message* (Jason Podwojski, December 2026).

- Repository: https://github.com/jason-podwojski/la-buse-cryptogram
- Report, web version: https://claude.ai/artifact/EfkBKxSqsV9ut8y5bRyi9h
- Report, permanent record: https://doi.org/10.5281/zenodo.25118712
- Report, PDF: [`docs/report.pdf`](docs/report.pdf)
- Working log of every session, including approaches that failed: [`docs/working-log.md`](docs/working-log.md)

## What this is

The 17-line cryptogram attributed to the pirate Olivier Levasseur ("La Buse") was published by Charles de La Roncière in 1934. This repository reads all 522 marks from a scan of that plate and tests whether the text hides a second message.

Findings in brief:

- The cipher is an ordinary pigpen with one key throughout.
- About 65% of the symbols read as French once dot slips and by-ear spelling are allowed; tentative readings take that to about 80%. The text is a list of folk charms and remedies.
- Every hidden-message scheme tested came out at chance level.
- No place, landmark, bearing, distance or coordinate was found.
- About a fifth of the text is unread or only guessed, and the original document has never been seen.

![Symbol grid](results/La%20Buse%20symbol%20grid.png)

## Run it

Python 3.10 or later.

```
pip install -r requirements.txt
python run_all.py
```

That rebuilds everything from the scan in about a minute: the symbol transcription, the figure, and every test. Each step's output is saved in `results/logs/`. To run some steps only, name them: `python run_all.py keys` or `python run_all.py 16 17`.

The `results/` folder already holds the output of a clean run, so you can read the numbers without running anything.

## Layout

| Path | Contents |
|---|---|
| `data/la_ronciere_1934_plate_scan.png` | The scan studied (1160 x 1277 px) |
| `src/` | The scripts; `run_all.py` runs them in order from this folder |
| `results/La Buse symbol transcription.csv` | One row per mark: line, position, reading, key cell, dotted, how checked, note |
| `results/La Buse symbol grid.png` | Every symbol in its own cell with readings and translations |
| `results/logs/` | Printed output of each step |
| `docs/` | The report (PDF and Markdown) and the working log |

## Which script backs which result

| Report section | Step in `run_all.py` | Script |
|---|---|---|
| Reading the symbols | 01 to 06 | `seg.py`, `glyphs.py`, `sym.py`, `read.py`, `dots.py`, `final.py` |
| The figure | 07 | `grid.py` |
| One key, simple substitution | 10 | `labuse.py` |
| Error model and corrupted-French controls | 11 to 14 | `repair.py`, `calib.py`, `tests.py` |
| 768 rotated, mirrored and refilled keys | 15 | `keys.py` |
| Symbol frequencies, read against unread | 16 | `freq.py` |
| Reversal, re-ordering, anagrams | 17 | `scramble.py` |
| Letters as numbers, pointers, running keys | 18 | `refs.py` |
| 906 letter-selection rules | 19 | `selection.py` (called `select.py` in the report) |
| Treasure vocabulary, digit runs, reading checks | 20 | `hunt.py` |
| Word search for the unread stretches | 21 to 24 | `mend.py`, `ear.py`, `guess.py`, `phon.py` |
| Period word list | not run by default | `oldlex.py` |

## What is hand-entered, and what is computed

Be clear about this before relying on any result.

- **The reference letters** in `src/read.py` (`REF`) were aligned to the glyphs and checked by eye. The classifier confirms that each glyph's shape is consistent with its letter; it does not read dots reliably. Of 522 glyphs, 139 were read at four times enlargement and 383 at line scale only.
- **Three grouping corrections** in `src/sym.py` (two touching pairs split, one paper speck dropped) were made by eye.
- **The readings** in `src/grid.py` (`RUNS`, `TENT`, `WEAK`) are proposals entered by hand at three confidence levels. `hunt.py` and `guess.py` check which letters each one changes and classify every change as a dot slip, a stroke slip or other.
- **Everything statistical** is computed, and each test has a shuffled-letter control.

## Notes for anyone rerunning

- Tests that use random shuffles are seeded. A run on Windows reproduced every figure in the logs of a Linux run exactly. Small differences remain possible across versions of `numpy` and `wordfreq`.
- French letter statistics are built from the `wordfreq` word list, not from a text corpus, so they lack cross-word context.
- `oldlex.py` builds a 1600 to 1790 word list from the open [FreEMmax_OA](https://github.com/FreEM-corpora/FreEMmax_OA) corpus, which is not included here. Clone it, then run `python src/oldlex.py path/to/freemmax_oa/0_source` from the `src` folder and rerun step 22. Without it, step 22 uses the modern list plus a short hand-picked period list; the candidates for the four hard stretches are the same either way.
- `grid.py` looks for DejaVu Sans, then Segoe UI or Arial. With a different font the figure's lettering will differ slightly.

## Not tested

A key that changes every few symbols; theories that use the positions of letters on the page as a map; anything about the physical original, which has never been produced. See the report's section on limits.

## Credits and prior work

The sceptical reading of this text as a miscopied charm or remedy was argued by Nick Pelling on Cipher Mysteries in 2013 and 2015. The key and first decryption are La Roncière's (*Le Flibustier mystérieux*, 1934). Full sources are in the report.

The analysis was directed by Jason Podwojski; the code was written and run by an AI assistant (Claude, Anthropic).

## Licence

Code: MIT, see [`LICENSE`](LICENSE). Report, figure, transcription and logs: CC BY 4.0, see [`LICENSE-docs.md`](LICENSE-docs.md). The scan reproduces a plate from a book published in 1934 and is included for study; its copyright status is not asserted here.

## Cite

Podwojski, J. (2026). *The La Buse cryptogram: a symbol-by-symbol reading and tests for a hidden message.* Zenodo. https://doi.org/10.5281/zenodo.25118712

Corrections and counter-arguments are welcome: open an issue, or write to jason.podwojski@outlook.com.
