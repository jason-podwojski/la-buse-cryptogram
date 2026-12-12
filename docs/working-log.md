# La Buse cryptogram: working log

Started 2026-12-11. Scripts: `labuse.py` (blind crack), `repair.py` (geometry-aware repair), `tests.py` (hidden-message tests).

## Status in one paragraph

The cipher layer is trivial and solved (pigpen, known since 1934). All 522 marks have been read from the scan and the published letters are faithful to them. About two-thirds of the text now reads as French once dot slips and by-ear spelling are allowed, and what it says is a string of folk charms and remedies: pigeon hearts, a honey ointment, half-brooded eggs, preventing a woman from something, a pin or needle on the ear, a dog, dried dung, a woman who wants a man, something in wine to put a man to sleep. A direct search for treasure, landmark, compass, distance, number and place words found none, and the idea of letter-coded coordinates has no support. Roughly a third is still unread (mostly lines 13, 16, 17 and scattered words). Nothing found so far says where anything is hidden.

## Material used

- Letter transcription: the 17-line "one version of many" cleartext from cipherfoundation.org (517 letters, two literal `2` digits, two `/` marks for unreadable glyphs). Word spaces in it are guesses and were ignored.
- Key geometry, reconstructed: grid cells `AB CD EF / GH IJ KL / MN OP QR`, X cells `ST UV XY Z`; Sources confirm A/B and C/D differ by a dot, and the accepted corrections (u/v, m/n, g/h) fit this layout. Checked against the image in session 2: the layout holds, and it is the **first** letter of each pair that carries the dot (a, c, e, g, i, k, m, o, q, s, u are dotted).
- Session 1 did not use the image. Session 2 did (scan supplied by Jason, 1160 x 1277 px).

## Experiment 1: blind crack (labuse.py)

Re-enciphered the cleartext with a random secret key, no spaces. Hill-climb on French quadgram statistics recovered 83.6% of characters in about a second, same result on three keys. Nearly all remaining errors were S/T swapped. S and T are a dot pair in the key, so the text itself has S/T confused often enough to blur their statistics.

Lesson: the cipher is not the obstacle.

## Experiment 2: geometry-aware repair (repair.py)

Word-level noisy-channel decoder. Each observed letter may be read as itself (free), its dot partner (cheap), a handwriting look-alike such as i/l, n/u, f/s (medium), or a rotated shape from the same grid class (dear). Unexplained letters cost most. A run of words counts as "readable" only if it is at least 8 letters long and cheap enough per letter.

Calibration, to keep it honest:

| Input | Share judged readable |
|---|---|
| Clean modern French, two control texts | 99–100% |
| The cryptogram's own letters, shuffled | 1.5% |
| The cryptogram | 66.7% |

First attempt was too lenient (it "found" mandela, graal, homer) and was tightened until shuffled text scored near zero. Some individual repairs are still wrong (pijon read as dijon, not pigeon; the lexicon is modern French). Treat the split as statistical, not as a translation.

Readable share by line:

| Line | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % | 65 | 53 | 100 | 97 | 97 | 97 | 100 | 57 | 39 | 41 | 87 | 67 | 3 | 77 | 84 | 38 | 0 |

Lines 3–7 are almost clean. The damage sits in blocks: the top two lines, a band at 8–10, line 13, and the last two lines.

Solid individual findings:

- All four K's become L with one dot flip, and three of them then make French: `ke` → `le`, `tires k e t 2 doeurs` → `tires les 2 coeurs` (three dot flips: k→l, t→s, d→c). K is not needed as a letter of this text.
- Line 7–8 repairs are almost all dot flips: `toit` → `soit`, `noitie` → `moitie`, `povr` → `pour`, `en pecger` → `empecher`.
- Of 13 hand-checked confident corrections, 9 are pure dot flips. The wrong letters, read in order (`k t d f k p o t n u v n g`), spell nothing; nor do the corrected ones.

## Experiment 3: is the residue a hidden message? (tests.py)

Hypothesis (Jason): the readable parts are noise or cover, and the rest carries the message.

Residue = the 172 letters outside readable runs.

| Test | Residue | What a separate hidden message would predict | What damaged French predicts |
|---|---|---|---|
| Index of coincidence | 0.066 (readable part 0.083, random 0.038) | near 0.038 if polyalphabetic or nulls | somewhat below French |
| Letter order under the standard key vs 300 shuffles | z = 5.6 | about 0 | clearly positive |
| Same test on control residues (real French + 12% dot flips + 5% random letters, 30 runs) | z = 4.5 ± 1.7, residue share 29% ± 12 | | matches the cryptogram (33%) |
| Best alternative key by blind hill-climb | −12.85 vs −13.06 ± 0.17 on shuffled residue | clearly better than shuffled | no better than overfit |
| Reversed, Atbash, all dots flipped, 25 Caesar shifts, every 2nd and 3rd letter | 0% re-readable | something readable | nothing |
| Share of "digit" letters (AEIOU LMNR) | 0.64 vs 0.67 in the whole text | enriched | same as French |

Reading: the residue is ordered like French under the same key (it still contains `vous n ave.. a vous serer la`, `il faut`, `qu un`), no second key reads it better than chance, and a control built from ordinary French with a modest error rate reproduces its size and statistics. So at the letter level the residue looks like more badly damaged text of the same kind, not a second layer.

Limits of this conclusion:

- 172 letters is a small sample. A short message, say under 30 letters, picked out by a rule we did not try, would not show up.
- The noise model is crude. The real residue is more French-like than the control residue (IoC 0.066 vs 0.052 ± 0.006), so the real errors are more structured than random letters.
- The transcription already forces every glyph into a letter. Anything encoded in glyphs that are *not* ordinary letters is invisible here. That is where the hypothesis is still alive.

## Open observation

The damage is in horizontal blocks, not scattered. That would fit a copy made from a physically worn original (edges and a fold), or sections with different content. The letter data cannot tell these apart.

## Session 2: reading the symbols from the image

Files: `La Buse symbol transcription.csv` (one row per mark), `La Buse annotated.png` (the scan with my reading under each glyph; red boxes mark the entries with a note).

### Method

1. Binarised the scan, found the 17 lines, grouped ink blobs into glyphs. Three segmentation faults were fixed by eye (two touching pairs split, one paper speck dropped). Result: 522 marks.
2. Classified each glyph's shape by nearest neighbours against all the others, and aligned the stream to the published letters.
3. Automatic dot detection was not reliable (dots touch strokes), so every glyph the classifier doubted, 139 of 522, was enlarged four times and read by eye. The other 383 were seen only at line scale.

### What the image shows

- **The published text matches the drawing.** Shape and dot agree with the published letter almost everywhere. The odd letters (k, the j's, `sqeseaj`, `dhrengt`) are really drawn that way. All four K's are properly dotted K shapes.
- **Corrections to the version used in session 1:** line 9 begins with a clear Q, not E, giving `vous n ave / qu a vous serer la` (= "vous n'avez qu'à vous serrer la..."). Line 9 has `dobaucgea` with a dotted G; undotted it is H, i.e. `debauchee` by one dot. The image has an E in line 5 (`patai e de la`), an N in line 13 (`kuune femm`) and a Q in line 15 (`oou q n dormir`) that the earlier version lacked, and one S fewer in line 2.
- **The Z question.** The chevron appears dotted three times (`jmez`, `prenez` twice) and undotted twice (`mettez`, `vpulez`). Since the first letter of each pair is the dotted one, the dotted form is the regular Z. Both forms sit where French needs a Z, so this looks like dot sloppiness, not a 27th symbol.
- **Seven glyphs have a dot outside the shape** (above or beside it) so the letter is genuinely either of a pair: line 1 pos 21 (i/j), 3/1 (e/f), 5/12 (o/p), 5/33 (m/n), 9/26 (o/p), 13/25 (e/f), 15/15 (c/d). Read in order they spell nothing either way (`jfpnpfd` or `ieomoec`).

### The marks that are not key shapes

| Where | What it is | Comment |
|---|---|---|
| Line 2 pos 1 | Ordinary numeral 2, with four loose dots under it | Sits before `doeurs` (coeurs): "2 hearts" |
| Line 6 pos 17 | Ordinary numeral 2 | Sits before `let casse`: "2 ... broken" |
| Line 14 pos 26 | Chevron with two dots, like two glyphs drawn on top of each other | Published as `s/u` |
| Line 15 pos 9 | Round stippled blot, not a pen stroke, with wide gaps either side | x = 340–362 px |
| Line 16 pos 9 | Plain slash | x = 315–347 px |
| Line 17 after pos 10 | A blank gap of 29 px (normal gap 12 px) | x = 380–409 px |

The blot, the slash and the blank are directly under one another on the last three lines. A stain or hole in the exemplar at that spot, which the copyist marked or skipped, explains all three at once. Line 6 is also indented by about 30 px. Those are the only spacing anomalies; every other gap is within normal spread, so there is no word-spacing or column code.

### Hypothesis check with the image reading

Letter tests re-run on the image-faithful text: residue 39% (was 33%), residue IoC 0.064, digit-letter share 0.655 against 0.67 overall. Same picture as before.

"The rest of the symbols form the message" now has little room at symbol level: there are only five non-letter marks, two of them are plain numerals used as numerals, and the other three plus the gap look like damage handling. Loose specks exist (about ten) but the scan is of a printed halftone, so specks are not trustworthy evidence.

### Still open

- A selection rule that picks ordinary letters out of the text (acrostic, grille, every nth symbol by some key). Simple fixed steps were tested on the residue only.
- Geometry: positions of particular letters on the page (the star-map type of theory). Not tested.
- The 383 glyphs not read at high zoom could hide a few more dot ambiguities.

## Session 3: phonetic repair and the treasure question

Scripts: `phon.py` (automatic phonetic search), `hunt.py` (reading checks, vocabulary search, digit test).

### Automatic phonetic search: mostly a failure, one useful number

A decoder that accepts any dictionary word that *sounds* like the observed letters (after up to two dot flips) over-generates badly with a modern 50,000-word list: it offers `prince`, `cocktail`, `mandela`. Its word choices are not usable. Its line scores are: every line except 13, 15 and 16 scores 1 to 3 standard deviations more French-like than shuffled letters, so the French character runs through nearly the whole text, not just the clean middle.

### Hand readings, each checked against the drawn symbols

Readings proposed by eye, then checked by program: every changed letter is classified as a dot flip (same shape, dot added or dropped), a stroke slip (one side of the shape missing), or other. None needed "other".

| As drawn | Reading | Changes |
|---|---|---|
| `tires k e t 2 doeurs` | tirez les 2 coeurs | k>l, t>s, d>c (all dots) |
| `ke patai e de la` | le passage de la (spelled `pasaje`) | k>l, t>s, i>j (all dots) |
| `vpulez olvs prenez` | voulez. Plus, prenez | p>o, o>p, v>u (all dots) |
| `toit a noitie couue` | soit a moitie couve | t>s, n>m, u>v (all dots) |
| `povr en pecger une femme` | pour empecher une femme | v>u, n>m, g>h (all dots) |
| `qu a vous serer la dobaucgea` | qu'a vous serrer la debauchee | g>h (dot) |
| `epingle ou eiuile tur lor/eil` | epingle ou aiguille sur l'oreille | t>s dot, i>g stroke |
| `de la mer de bien tecje` | de la merde bien seche | t>s (dot) |
| `un chien tupq` | un chien turc | p>r stroke |
| `dans du ui [blot]` | dans du vin | u>v (dot); the blot sits where the n would be |
| `oouq n dormir un homm` | pour endormir un homme | o>p, q>r (dots) |
| `une femm rq i veut se faire d un` | une femme qui veut se faire d'un... | as drawn |
| `fous en faites une ongat` | vous en faites un onguent | as drawn (by-ear spelling) |

New in this session, as far as this log goes: `le passage`, `plus`, `aiguille sur l'oreille` (it runs across the line 10/11 break), `dans du vin`, `pour endormir`. `couve` (brooded) suggests the `2 let casse` are eggs. Some of these may already be in the literature; not checked.

Caveat: these are my readings. Each is short, French, on-topic and needs only dot or stroke slips, but they are not proven, and with enough freedom one can always find some French.

### What the text is about

Taken together the readable parts are charms and remedies, mostly about women, men and sex, in the style of a popular grimoire. That matches the sceptical view already in the sources. Nothing in them concerns the sea, a ship, a place or valuables.

### Looking for a location directly

How a location would have been written around 1720-1730: latitude was measurable at sea to a fraction of a degree; longitude was not (no chronometers), so positions were given as a latitude plus bearings and distances from named landmarks, in leagues, toises, feet or paces, with compass points. French charts counted longitude from Ferro or Paris when they gave it at all. So the thing to look for is place names, landmarks, compass words, units and numbers.

- **Vocabulary search.** 90 words (tresor, argent, coffre, cache, nord, ouest, lieue, toise, pied, degre, latitude, anse, roche, riviere, caverne, arbre, pointe, ancre, navire, the numbers deux to mille, mahe, bourbon, madagascar and so on), matched allowing dot flips. Hits in the text: 0. Hits expected in shuffled text: 0.2.
- **Numbers.** The writer draws numerals as numerals: the two 2s. No other numeral appears anywhere.
- **Letter-coded digits** (a e i o u = 1-5, l m n r = 6-9). Runs of five or more such letters: 17, against 22.9 +- 2.6 in shuffled text, so fewer than chance, not more. The longest runs are ordinary words (`miel`, `cuillere`, `oreil`, `dormir`, `chemin`).

Conclusion for now: no location, worded or numeric, in the two-thirds that can be read, and no statistical sign of one in the rest. The unread third cannot be ruled out, but it shares the same letter statistics and sits inside the same recipes.

## Session 4: a rearranged key, and the grimoire comparison

Script: `keys.py` (needs `repair.py` and `La Buse symbol transcription.csv` in the same folder).

### Was the grid turned, flipped or filled differently?

Hypothesis (Jason): same noughts-and-crosses shapes, but the letters sit in different cells, for all or part of the text.

Tested 768 keys on the drawn symbols: 6 ways of filling the grids (La Ronciere's pairs by rows, pairs by columns, reversed alphabet, classic pigpen with A-I plain and J-R dotted, classic by columns, a J-less alphabet) x 8 rotations and mirror images of the 3x3 grid x 8 of the X grid x dots swapped or not.

| Test | Result |
|---|---|
| Whole text | La Ronciere's key scores -11.81 (higher is more French-like). The next best different key scores -13.75; the median key -18.29. |
| Each line separately | On 16 of 17 lines no alternative key beats the standard one. On line 13 the best alternative is marginally ahead (-14.26 against -14.48), but that is no better than the best of 768 keys on the same glyphs shuffled (z = -0.2), i.e. chance. |
| The unread stretches pooled (161 glyphs) | Standard key -12.81; best alternative -14.52; best of 768 on shuffled glyphs -15.01 +- 0.35. The standard key is the only one that stands out. |

Together with experiment 1 (a blind search over every possible letter-to-shape assignment converged on the same key), this rules out a re-arranged key for the whole text, for any single line, and for the unread parts as a group. Not excluded: a key that changes every few symbols, which would be undetectable at this length and is not what a pigpen writer of the period would do.

A side result: the unread stretches under the standard key score 6 standard deviations above shuffled, so they are damaged French, not noise.

### Comparison with the Petit Albert

Checked the 1782 edition online (esotericarchives.com, two pages; the reader saw about the first 85% of each). Looked for nine motifs from the cryptogram.

- No passage matches the cryptogram's wording. No half-brooded eggs, no pin or needle on the ear, no dog with dried dung, no wine to put a man to sleep in the part seen.
- Close relatives exist: a love recipe using a dove's heart; a recipe "pour empecher que la femme puisse paillarder" that uses honey; many recipes for a woman or man to be loved; recipes about dogs and about inducing sleep.

So the cryptogram is not a copy of the Petit Albert as printed, but it is the same kind of text on the same topics, down to "pour empecher une femme..." with honey nearby. A manuscript charm collection or a different chapbook remains the likely source. Not yet checked: Grand Albert, Dragon Rouge, Poule Noire, and the unseen tail of each Petit Albert page.

## Session 5: symbol grid

`La Buse symbol grid.png` (built by `grid.py`) replaces the earlier annotated scan. One cell per drawn symbol, row for row, with the letter under each. Seventeen runs that read as French are bracketed with the French and an English translation; they cover 65% of the symbols. Letters that have to be changed for a reading are shown as drawn→needed. Red cells are the three marks that are neither key symbols nor explained: the two-dot chevron (line 14, position 26), the blot (15/9) and the slash (16/9). Purple cells are the two numerals. Readings marked ? (horse's head, Turkish dog, il faut) need a slip that is not a plain dot error.

## Session 6: do the unread parts use a second key? (freq.py)

Hypothesis (Jason): a known phrase written with the key, with other words inserted that are scrambled by a second or altered key. Test: compare how often each symbol occurs in the unread parts (180 letters) with the read parts (337 letters). A second key would move the common symbols to different shapes.

- Most common symbol in both parts is the same one (dotted L = E): 19.0% read, 17.8% unread. The rest of the top ten are the same letters in slightly different order.
- Correlation of the two frequency profiles: 0.94. Two samples of the read part of the same sizes give 0.89 +- 0.04, so the unread part is as close to the read part as the read part is to itself.
- If the unread part were under any different letter-to-symbol key the expected correlation is 0.00 +- 0.20; the best of 2,000 random keys reached 0.71.
- Repeated three-symbol groups in the unread part are French-looking under the standard key (ren, dre, eng, fur, len, run).

Result: the unread parts are written with the same key. Any second-key idea (a full second alphabet, or the grid turned or refilled, session 4) is now excluded by three independent tests. What frequencies cannot exclude is the same key with the letters of a word put in a different order (anagram or reversal), since that leaves the counts unchanged.

## Session 7: are the unread words reversed or jumbled? (scramble.py)

Thirteen unread stretches of four or more letters (180 letters). Scoring: cost per letter of the best split into French words, one dot slip allowed per word; lower is more French-like. A small grimoire vocabulary was added to the word list.

- **Reversal and block re-ordering.** Each stretch was tried reversed, reversed in blocks of 2 to 6 at every offset, and de-interleaved two ways (23 re-orderings). No stretch improves by more than the same search gains on its own letters shuffled (z between -1.9 and +1.3; nothing near significance after 13 stretches x 23 tries).
- **Pooled.** As written 4.65, reversed 5.50, fully shuffled 5.65. The written order is the most French-like order tested, and reversal is as bad as random.
- **Anagrams.** Windows of 5 to 10 letters that rearrange into a French word: 62, against 48.6 +- 10.7 for the same stretches shuffled (1.3 standard deviations). Of seven letters or more: 16 against 10.9 +- 4.9. With one dot slip allowed: 167 against 135.9 +- 15.0. Not significant. The hits are what chance produces: `jnourlaire` = journalier, `airepiter` = piraterie, `engraaie` = araignee. The pirate word is a coincidence of the same kind as the others; shuffled controls produce about eleven seven-letter anagrams every time.

Result: no sign that the unread words are reversed, block-shuffled or anagrammed. The letters are most French-like in the order they stand.

### Where this leaves the scrambling idea

Excluded so far for the unread third: a different key (three tests), a re-ordered key, and re-ordered letters. Its statistics are those of the readable French with more errors. The explanation that fits every test is damage in copying, heavier in some places than others.

## Session 8: are the unread letters numbers or pointers into the recipe? (refs.py)

Hypotheses (Jason): the unread letters refer to the readable recipe, which is the source of the hidden message; or letters such as `a p r e j m e z` stand for their alphabet numbers and the key is used a second way.

24 schemes, each applied to the 180 unread letters and scored for French-likeness (higher is better), with the same scheme applied to the unread letters shuffled as the control:

- **Pointers:** a=1, b=2 ... picks the nth letter of the whole text, of the readable text (from the start, from the end, as a running count), of the same line, or n places forward or back from where it stands.
- **Grid references:** pairs of letters as (line, position) or (position, line), both alignments.
- **Number arithmetic:** unread letter plus or minus the readable text as a running key; plus or minus the letter directly above or below; minus the previous letter; plus or minus its own position or line number; 25 alphabet shifts; 19 keywords (labuse, levasseur, olivier, pigeon, coeur, tresor, mahe ...) as Vigenere keys in both directions.

| | Score |
|---|---|
| Unread letters as written | -12.88 |
| The same letters shuffled | -15.09 +- 0.35 |
| Best output of any scheme (grid reference, line then position) | -13.65, z = +0.8 against its control |
| Highest z of any scheme (best of 19 keywords) | z = +2.9, but score -16.75 |

With 24 schemes, a top z of about +2 is expected from chance, and the +2.9 case produces text far less French-like than the letters it started from. No scheme yields output as French-like as the raw unread letters.

The general point: if the unread letters were numbers or pointers, they would not themselves look like French. They do (E most common at 17.8%, French letter order 6 standard deviations above shuffled). A pointer scheme cannot produce that except by accident.

`aprejmez` as numbers is 1, 16, 18, 5, 10, 13, 5, 26. As grid references the pairs give e, -, p, o or e, d, i, -. Nothing.

## Session 9: mending the unread words as miswritten French (mend.py)

Aim (Jason): show the unread parts belong to the known text. For each unread stretch, search for French words it could be if written with the key but written wrong. Slips allowed, cheapest first: a dot added or dropped; by-ear spelling (dropped double or silent letter, g/j, c/k/q, s/c/z); a missing or extra stroke; a handwriting look-alike in the text being enciphered; one glyph ignored; anything else. Control: the same search on the stretch's own letters shuffled. Cost is per letter, lower is better.

| Stretch | Best candidates | Cost | Chance level | Verdict |
|---|---|---|---|---|
| `aprejmez` (before "une paire de pigeons") | **apprenez** / **a prenez** | 2.40 / 2.74 | 4.58 +- 0.54 | About 4 sd better than chance. Needs two slips: ignore the D-shaped glyph, and m>n (one dot). |
| `jnourlairepiter` (between "sur l'oreille" and "un chien turc") | pour faire pisser / pour faire poser | 3.18-3.36 | 4.27 +- 0.29 | About 3.5 sd. "pour ... faire" is solid; the verb is a guess. |
| `efovtre` (between "miel" and "vous en faites un onguent") | e(t) foutre / outre / votre | 3.36-4.21 | 4.27 +- 0.38 | About 2.4 sd. `foutre` needs only v>u (one dot); as a noun it was the period's vulgar word for semen, which would suit a love charm, but `outre` and `soufre` have also been proposed. |
| `vengraaietpor` | venir ... et pour | 3.58 | 4.34 +- 0.38 | 2 sd; only "et pour" is believable. |
| `hmetsedete` | messe/mette cette | 3.63 | 4.29 +- 0.37 | 1.8 sd; not convincing. |
| `funekort`, `pertotitousn`, `dhrengt`, `qeseaj` | nothing sensible | | | At chance level. |

The `aprejmez` result in detail. The fifth glyph is the rounded D, the one malformed letter shape in the whole document. Read as: the writer began the N of "prenez", botched it, and wrote it again beside it with a stray dot (making M). That gives `a prenez` or, with the writer's habit of dropping double letters (`serer` for serrer), `apprenez`. Either way the sentence is "(A) prenez une paire de pigeons, tirez les 2 coeurs". La Ronciere printed "Prenez" here in 1934; this shows the route from the drawn symbols to that word.

Score so far: three unread stretches mend into the surrounding recipe text with small slips, two partly, four not at all. The four that resist need either more damage than simple slips or words missing from a modern word list.

## Session 10: sounds-like and old-word matching (ear.py), grid updated

Extended the mending search two ways. Every dictionary word was also entered under the spellings a by-ear writer might use (the text itself has `shien` for chien, `serer` for serrer, `pijon` for pigeon), and about 300 period and grimoire words were added (pertuis, licol, estain, engrosser, paillarder, fiente and so on, plus old spellings such as teste, estre, faict). A turned shape was added as a possible slip. Control as before: the stretch's own letters shuffled.

| Stretch | Best now | Against chance | Verdict |
|---|---|---|---|
| `funekort` | une lors / fume lors | -1.1 sd | Still unread |
| `pertotitousn` | part aussi tous | -1.8 sd | Still unread |
| `dhrengt` | rangs / harengs / grenat | -1.0 sd | Still unread |
| `qeseaj` | nothing | +0.8 sd | Still unread |
| `jnourlairepiter` | pour faire pisser | -3.8 sd | "pour faire" holds; verb uncertain |
| lines 16-17 tail (`nrendre udlqu un diffur ...`) | prendre ... quelqu'un ... et les | -3.4 sd | New: "(en) prendre" and "(que)lqu'un" are plausible; the rest is not |
| `runvovlenquilniseiudfku` | no coherent phrase | -2.8 sd | French-like, unread |

The four hard stretches did not yield to sounds-like or old-word matching. They stay unread. Three of them sit at the join between two recipes or right after a verb that needs an object, which is where an unusual word (an ingredient, a body part, a condition) would be expected.

`La Buse symbol grid.png` now carries five tentative readings as dashed blue bars: (A) prenez, e(t) foutre / outre / soufre, pour faire, (en) prendre, (que)lqu'un. Solid readings cover 65% of the symbols; with the tentative ones, 72%.

## Session 11: a real period vocabulary (oldlex.py, ear.py re-run)

Source: FreEMmax_OA, the open-access version of the FreEM corpus of Early Modern French (github.com/FreEM-corpora/FreEMmax_OA), cloned into the workspace. `oldlex.py` takes the 123 documents it could date to 1600-1790 (11.3 million words, 181,774 distinct forms, original spellings) and keeps the 49,963 forms used at least three times in at least two documents. 32,362 of those were not in the modern list, including period spellings (icelle, pertuis, esguille, estain).

Re-ran the sounds-like search with this list merged in. Result: no change for the four hard stretches.

| Stretch | Best with period vocabulary | Against chance |
|---|---|---|
| `funekort` | une lors / fume lors | -1.1 sd |
| `pertotitousn` | perso titius / part aussi tous | -2.0 sd |
| `dhrengt` | rangs / granit / harengs | -1.0 sd |
| `qeseaj` | nothing | +1.6 sd |

The other stretches kept the same candidates as session 10. So general period vocabulary was not what was missing. Caveat: the corpus is mostly literature, theatre, sermons and learned prose; folk-remedy words are thin in it (paillarder and engrosser occur once each, fiente six times).

## Session 12: best-guess words for the gaps, checked against the symbols (guess.py)

Method: guess the word from context, spell it the way this writer spells (by ear), then align it with the drawn letters and list the slips needed. Warning on the statistics: the guesses were made while looking at the letters, so a low cost here shows a guess is *possible with few slips*, not that it is right. Several rival guesses often fit equally well.

### Step letters

Idea (Jason): a, b, c mark the steps, so the first letter of each recipe should be ignored. Checked: the letters just before the recipe openings are a, u, (none), e ... with no alphabetical sequence, and the letter b occurs only twice in the whole text, both inside words (`dobauc`, `bien`). So there is no a-b-c series. The opening A stands alone and may be a heading.

What the check did show: most of the loose single letters are small words written by ear.

| Loose letters | Reads as | Evidence |
|---|---|---|
| `qe`, `qi` | que, qui | `qi veut` = qui veut (as drawn) |
| `k` | qu' | `k une femm` = qu'une femme (La Ronciere: k'unne) |
| `n` | en | `pour n dormir` = pour endormir; `faut n rendre`; `vous n voulez` |
| `e`, or `f` by a dot slip | et | `f k une femm` = et qu'une femme; `f une kort`; `e fovtre` |

### Best guesses

| As drawn | Best guess | Slips needed | Confidence |
|---|---|---|---|
| `qe seaj` | que seche(z) (he spells it `secje` on line 12) | a>c, one missing stroke | Good |
| `f une kort` | et une corde / et une courte | f>e dot, then t>d or a missing u | Fair; which noun is open |
| `f k une femm` | et qu'une femme | f>e dot | Good |
| `hmet se dete[mark]dre` | h(o)mme et se detendre | missing o; the unknown two-dot mark read as N | Fair; `defendre` fits nearly as well |
| `... tous n voulez` | vous en voulez | t>v, shape turned | Good for these words |
| `pertoti` before it | porte si / partout ou / personne que | 2 to 4 slips each | Open: three rivals fit equally |
| `vengraai` | vengerai / venger | 1 or 2 by-ear slips | Fair |
| `j n our la ire piter` | pour la faire pisser / peter / quitter | n>p stroke, missing f | "pour la faire" good; verb open |
| `un lenen` | un lavement | two missing letters, n>m dot | Weak |
| `dhrengt` | d'haranguer; d'etre enceinte | 4 and 6 slips | Weak |
| `filttins` | fil d'etain | 4 slips | Weak |
| `tecu` | tetu | 2 slips | Weak |

### Read-through with the guesses in (square brackets = guess, ? = weak)

1. A. Prenez une paire de pigeons, tirez les 2 coeurs [que vous sechez]; tete [de] cheval [et une corde?] ...
   *A. Take a pair of pigeons, pull out the 2 hearts [which you dry]; a horse's head [and a rope?] ...*
2. Prenez une cuillere de miel [et ...], vous en faites un onguent, mettez sur le passage de la [porte? personne?] ... vous [en] voulez.
   *Take a spoonful of honey [and ...], make an ointment of it, put it on the path of the [door? person?] ... you want.*
3. Plus, prenez 2 [oeufs?] casses sur le chemin; il faut que ce soit a moitie couve.
   *Next, take 2 [eggs?] broken on the road; it must be half-brooded.*
4. Pour empecher une femme [d'haranguer??], vous n'avez qu'a vous serrer la debauchee.
   *To stop a woman [nagging??], you need only hold the debauched woman close.*
5. Et pour [venger?] ... epingle ou aiguille sur l'oreille [pour la faire ...].
   *And to [avenge?] ... a pin or needle on the ear [to make her/it ...].*
6. Un chien turc: [un lavement??] de la merde bien seche et sur ...
   *A Turkish dog: [an enema??] of well-dried dung and on ...*
7. [Et qu'une] femme qui veut se faire d'un homme [et se detendre?]: dans du vin, pour endormir un homme.
   *[And if a] woman wants to ... of a man [and relax?]: in wine, to put a man to sleep.*
8. ... il faut en prendre [ou de quelqu'un] ...
   *... one must take some [or from someone] ...*

## Session 13: grid completed with the context guesses

`La Buse symbol grid.png` now also carries the good and fair guesses from session 12 as dashed blue bars marked [guess]: que seche(z), et une corde / courte, vous en, venger(ai), et qu', h(o)mme et se detendre. The unknown two-dot mark on line 14 stays boxed in red and is labelled ?→n, since the `detendre` reading would make it a damaged N. Open or weak guesses (`pertoti`, `dhrengt`, `un lenen`, `filttins`, `tecu`, the verb after "pour la faire") are left unmarked. Coverage: solid readings 65% of symbols; with tentative readings and guesses, 80%.

The 22-line version: only a 474 x 632 px photo could be found (symbols about 4 px across), unreadable. It confirms 22 lines, a heading line and decorative drawings. The owners do not release a better image and the document is widely thought to be modern, so it is dropped as a source.

## Session 14: selection tests (select.py)

Question: does picking letters out of the text by a rule spell anything? 906 selections in five families, each read forwards and backwards and scored for French-likeness. Control: the same selections applied to the text's letters shuffled 200 times; for each family the best result is compared with the best that chance gives across that whole family.

| Family | Selections | Most French-like | Its z | Best z chance gives | p |
|---|---|---|---|---|---|
| Line picks (1st to 6th letter of each line, same from the end, diagonals, middle, first and last) | 17 | 4th from the end of each line: `skinolonurpumeoul` | +0.8 | 1.8 +- 0.5 | 0.99 |
| Columns as drawn (each column, each pair of columns) | 63 | columns 24-25 | +2.5 | 2.3 +- 0.4 | 0.30 |
| Every nth letter, n = 2 to 40, every starting point | 819 | every 29th from letter 27: `ennetsanertejusnl` | +3.0 | 3.0 +- 0.3 | 0.39 |
| Prime, triangular, square, Fibonacci positions | 4 | prime positions | +1.1 | 1.0 +- 0.7 | 0.41 |
| Letters beside the non-letter marks; the odd-dot glyphs | 3 | two letters after each mark: `doledroopl` | +0.5 | 0.8 +- 0.7 | 0.70 |

For the record: line initials read `adfdmvepqnelnideu`, line finals `ttetnheeernuqerql`, the main diagonal `aoliezfeeoiriuoru`.

Result: nothing. In every family the best selection is what chance produces. No acrostic, column message, skip code or position code.

### Hidden-message schemes now tested and excluded

A second or altered key (three ways); a turned, mirrored or refilled grid (768 variants); reversal, block shuffles and anagrams; letters as numbers, pointers, grid references, running keys and keyword ciphers (24 schemes); letter-coded digits; selection by line, column, interval and position (906 selections); spacing; non-letter marks. Not testable from this image: invisible or physical features of an original nobody has seen.

## Session 15: grid with every gap filled

`La Buse symbol grid.png` now has a third class of bar, orange dotted, for gap-fillers: plausible but weak guesses that make the text read through. They are not findings. Three confidence levels on the grid: green solid (read, 65% of symbols), blue dashed (tentative or context guess, to 80%), orange dotted (gap-filler, to 99%). Left unmarked: a stray `j` (line 11), `r u n` (lines 12-13), one `u`, the blot and the slash.

Gap-fillers added: fil d'etain / chien tetu (line 3); porte si, or personne que (5); d'haranguer, or d'etre enceinte (8); et porte (10); pisser, or peter (11); un lavement (11-12); voulant qu'il ... nuise (13); reste comme (15-16); ou de (16); different que ceci ... les ... (17).

## Next steps

0. Find a second witness: the 22-line version, or La Ronciere's own 1934 plate, and compare symbol by symbol. Where two copies differ, the difference shows what the damaged words were.
1. Grand Albert and the other chapbooks, searching for the three most distinctive motifs: half-brooded eggs broken on the road, pin or needle on the ear, dried dung and a dog.
2. Use the Petit Albert's vocabulary (paillarder, aiguillette and so on) as a period word list for the unread stretches, especially `dhrengt` after "pour empecher une femme".
3. Selection tests on the full stream (line initials and finals, columns, every nth letter) against shuffled controls.
4. Compare with the 22-line "second" cryptogram.

## Sources

- https://cipherfoundation.org/?p=28 (transcription)
- https://ciphermysteries.com/2013/04/20/la-buses-le-butins-pirate-cipher-part-2 (key notes, digits, dot errors)
- https://ciphermysteries.com/2015/03/30/la-buses-cryptogram-and-french-love-magic (line 8 dot corrections, copy evidence)
- https://en.wikipedia.org/wiki/Cryptogram_of_Olivier_Levasseur (background)
- https://sites.google.com/view/labuse (embedded-symbol theory)
- http://www.gjbath.com/Misc/LaBuse.htm (character counts, K anomaly)
- https://www.esotericarchives.com/solomon/petitalb.htm and https://www.esotericarchives.com/solomon/petital2.htm (Petit Albert, 1782 edition)
- https://github.com/FreEM-corpora/FreEMmax_OA (open Early Modern French corpus, used for the period word list)
