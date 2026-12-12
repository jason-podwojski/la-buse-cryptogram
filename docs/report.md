# The La Buse cryptogram: a symbol-by-symbol reading and tests for a hidden message

Dec 11, 2026 · Jason Podwojski · <jason.podwojski@outlook.com> · DOI [10.5281/zenodo.25118712](https://doi.org/10.5281/zenodo.25118712)

## Summary

The 17-line La Buse cryptogram is an ordinary pigpen cipher of a French charm text, and nothing readable in it locates a treasure.

- **The symbols.** All 522 marks were read from a scan of the 1934 plate. La Roncière's key holds throughout. Only five marks are not key shapes: two plain numeral 2s, one overdrawn glyph, one blot and one slash.
- **The text.** 65% of the symbols read as French once two kinds of error are allowed: a dot added or dropped, and spelling by ear. Tentative readings take that to 80%.
- **The content.** The readable text is a run of folk charms and remedies: pigeon hearts, a honey ointment, half-brooded eggs, a pin or needle on the ear, a dog, dried dung, wine to put a man to sleep.
- **Hidden messages.** Every scheme tested came out at chance level: a second key, 768 rearranged keys, re-ordered letters, letters as numbers or pointers, and 906 letter-selection rules.
- **A location.** A search for 90 treasure, landmark, compass, distance and place words found none. The only numbers are the two 2s, used as quantities in recipes.
- **What is not settled.** About a fifth of the text is unread or only guessed. The original document has never been seen, so nothing here tests its physical features.

The view that the text is a miscopied remedy or charm is not new; Nick Pelling argued it in 2013 and 2015. What this report adds is a symbol-by-symbol reading from the image, a quantified error model, and controlled tests of the hidden-message hypotheses.

## The document and the question

The cryptogram is a 17-line block of pigpen symbols first published by Charles de La Roncière in 1934, with a key and a partial decryption. Legend ties it to the pirate Olivier Levasseur, "La Buse", hanged on Réunion in 1730, and to a hidden treasure.

The original paper has never been produced. La Roncière's printed plate is the earliest witness, and it is the image studied here. A 22-line version with drawings circulates online; only a 474 × 632 pixel photograph of it could be found, too small to read, and it is widely regarded as modern. It is not used.

La Roncière's decryption is mostly French but breaks down in places, and he left gaps. Two explanations compete. One says the unreadable parts hide a second message, the location of the treasure. The other says the whole text is ordinary and was damaged in copying.

This report tests the first explanation as hard as it can, and measures how much of the text the second one accounts for.

## Reading the symbols

All 522 marks on the plate were read directly from a 1160 × 1277 pixel scan, independently of any published transcription.

### Method

1. The scan was binarised and split into 17 lines. Ink blobs were grouped into glyphs; three grouping faults were corrected by eye.
2. Each glyph's shape was classified by comparison with all the others.
3. Dots often touch the strokes, so automatic dot detection was not trusted. The 139 glyphs the classifier doubted were enlarged four times and read by eye. The other 383 were checked only at line scale.

### The key

La Roncière's key is confirmed. Letters sit in pairs in a noughts-and-crosses grid and an X-shaped grid. The shape gives the pair; a dot marks the first letter of the pair.

| Grid cell | Top left | Top middle | Top right | Middle left | Centre | Middle right | Bottom left | Bottom middle | Bottom right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dotted | A | C | E | G | I | K | M | O | Q |
| Plain | B | D | F | H | J | L | N | P | R |

| X cell | Top (V shape) | Right (< shape) | Left (> shape) | Bottom (^ shape) |
| --- | --- | --- | --- | --- |
| Dotted | S | U | X | Z |
| Plain | T | V | Y | Z |

Three consequences follow from this layout.

- **One dot changes one letter into its partner.** C and D, M and N, G and H, S and T, U and V, K and L differ only by a dot. Most errors in the text are of exactly this kind.
- **The "dotted Z" is the regular Z.** The chevron appears dotted three times and plain twice, always at the end of an *-ez* verb. It is not a 27th symbol or a pointer.
- **The published letters are faithful to the drawing.** Odd strings such as `dhrengt` and the four K's are drawn that way. The gibberish is in the symbols, not in a transcriber's reading.

### Marks that are not key shapes

| Where | What it is | Reading |
| --- | --- | --- |
| Line 2, position 1 | Plain numeral 2 | "2 cœurs", two hearts |
| Line 6, position 17 | Plain numeral 2 | "2 … cassés", two … broken |
| Line 14, position 26 | A chevron with two dots, like two glyphs overdrawn | Unknown; N would give *détendre* |
| Line 15, position 9 | A round stippled blot, not a pen stroke | Unknown |
| Line 16, position 9 | A plain slash | Unknown |

The blot, the slash and an unusually wide blank on line 17 lie directly under one another, between 315 and 410 pixels from the left edge. A stain or hole at that spot in the document being copied would explain all three.

Seven further glyphs carry a dot outside the shape, so each could be either letter of its pair. Read in order they spell nothing either way. Apart from the gaps just described and an indent on line 6, the spacing between glyphs is uniform.

The figure below shows every symbol with its reading.

&#91;image: The cryptogram symbol by symbol: each cell is one drawn mark cut from the scan, with its letter beneath. Green bars are solid readings, blue dashed bars tentative readings, orange dotted bars weak gap-fillers. Red boxes mark the three unexplained marks; purple boxes the two numerals. A copyright line runs along the foot.\]

*Each cell is one drawn mark with its letter beneath. Green: solid reading. Blue dashed: tentative. Orange dotted: weak gap-filler. Red box: unexplained mark. Purple box: numeral. Orange letters show a letter as drawn and the letter the reading needs.*

## What the text says

The text is a list of charms and remedies written by ear and copied with frequent dot errors; 65% of the symbols fall inside runs that read as French.

### Two kinds of error

- **Spelling by ear.** `pijon` for pigeon, `mielle` for miel, `serer` for serrer, `shien` for chien, `qi` for qui. Small words shrink to a letter: `n` for en, `k` for qu', `e` for et.
- **Dot slips.** `doeurs` for cœurs, `povr` for pour, `en pecger` for empêcher. Nobody misspells C as D; these only make sense as a dot added or dropped when the symbols were drawn or copied.

The two patterns suggest two hands: someone who wrote French by ear, and someone who enciphered or copied it without following the sense. That is an inference, not something the plate proves.

### Readings that need only small slips

Each reading was checked by program against the drawn symbols. Every changed letter is a dot slip unless noted.

| As drawn | Reading | English | Letters changed |
| --- | --- | --- | --- |
| `une paire de pijon tires k e t 2 doeurs` | une paire de pigeons, tirez les 2 cœurs | a pair of pigeons, pull out the 2 hearts | k→l, t→s, d→c |
| `prenez une culliere de mielle` | prenez une cuillère de miel | take a spoonful of honey | two letters transposed |
| `fous en faites une ongat` | vous en faites un onguent | you make an ointment of it | f→v by ear |
| `mettez sur ke patai e de la` | mettez sur le passage de la … | put it on the path of the … | k→l, t→s, i→j |
| `vpulez olvs prenez 2 let casse sur le chemin` | … voulez. Plus, prenez 2 \[œufs?\] cassés sur le chemin | … you want. Next, take 2 \[eggs?\] broken on the road | p→o, o→p, v→u |
| `il faut qoe ut toit a noitie couue` | il faut que ce soit à moitié couvé | it must be half-brooded | t→s, n→m, u→v |
| `povr en pecger une femme` | pour empêcher une femme … | to prevent a woman from … | v→u, n→m, g→h |
| `vous n ave qu a vous serer la dobaucgea` | vous n'avez qu'à vous serrer la débauchée | you need only hold the debauched woman close | g→h |
| `epingle ou eiuile tur lor eil` | épingle ou aiguille sur l'oreille | pin or needle on the ear | t→s; i→g, a missing stroke |
| `de la mer de bien tecje et sur` | de la merde bien sèche et sur … | well-dried dung, and on … | t→s |
| `une femm r qi veut se faire d un` | une femme qui veut se faire … d'un … | a woman who wants to make herself … by a … | none |
| `dans du ui` + blot | dans du vin | in wine | u→v; the blot sits where the N would be |
| `oouq n dormir un homm` | pour endormir un homme | to put a man to sleep | o→p, q→r |

### Tentative readings

These fit with few slips but rivals exist, or the slip is not a plain dot error. Together with the readings above they cover 80% of the symbols.

| As drawn | Reading | English | Note |
| --- | --- | --- | --- |
| `a p r e [D] m e z` | (A) prenez | (A) take | The rounded D glyph read as a botched N, then m→n. La Roncière printed "Prenez". |
| `qe seaj` | que sèche(z) | which you dry | One missing stroke. The writer spells sèche `secje` on line 12. |
| `tete cheral` | tête de cheval | horse's head | r→v is not a dot slip |
| `f une kort` | et une corde, or courte | and a rope, or "a short …" | Noun open |
| `e fovtre` | et outre, soufre, or foutre | and besides, sulphur, or a vulgar word for semen | Three candidates; the last needs only one dot |
| `tous n voulez` | vous en voulez | you want some | One shape turned |
| `vengraai` | venger(ai) | avenge | By-ear spelling |
| `nour la ire` | pour (la) faire | to make (her, it) | Verb that follows is open |
| `un chien tupq` | un chien turc | a Turkish dog | p→r, a missing stroke |
| `f k une femm` | et qu'une femme | and if a woman | One dot |
| `hmet se dete[mark]dre` | homme et se détendre | man, and relax | Unknown mark read as N; *défendre* fits nearly as well |
| `pl faut n rendre` | il faut en prendre | one must take some | Two missing strokes |
| `lqu un` | quelqu'un | someone | Start of word missing |

### Read-through

Square brackets mark tentative readings; dots mark text that is unread.

1. (A) Take a pair of pigeons, pull out the 2 hearts \[which you dry\]; \[a horse's head and a rope\] …
2. Take a spoonful of honey \[and …\]; you make an ointment of it; put it on the path of the … you want.
3. Next, take 2 \[eggs?\] broken on the road; it must be half-brooded.
4. To prevent a woman from …, you need only hold the debauched woman close.
5. And to \[avenge\] … a pin or needle on the ear, \[to make …\].
6. &#91;A Turkish dog\] … well-dried dung, and on …
7. &#91;And if\] a woman wants to make herself … by a \[man and relax\]: in wine, to put a man to sleep.
8. … \[one must take some\] … \[someone\] …

### Still unread

Four short stretches resisted every method: `filttins hien tecu` (line 3), `pertoti` (line 5), `dhrengt` (line 8) and `un lenen` (lines 11 to 12), along with most of lines 13 and 17. Weak gap-filling guesses for them are shown on the figure in orange and should not be relied on.

## Tests for a hidden message

No test found a second message: in every case the unread part of the text behaves like the readable part with more errors in it.

Each test has a control. The same procedure is run on the same letters shuffled, so a result counts only if it beats what chance gives. "Unread part" means the roughly 180 letters outside the solid readings.

| Hypothesis | Test | Result | Verdict |
| --- | --- | --- | --- |
| The cipher is not a simple substitution | The text was re-enciphered under a random key and attacked blind with French letter statistics | 84% of letters recovered in about a second; the search lands on La Roncière's key | One key, simple substitution |
| The grid was turned, mirrored or filled differently | 768 keys: 6 fill orders × 8 grid symmetries × 8 X-grid symmetries × dots swapped or not, scored on the whole text, on each line and on the unread part | Standard key −11.81; next best −13.75; median −18.29 (higher is more French-like). No line and no group of lines prefers another key beyond chance | Excluded |
| The unread part uses a second key | Symbol frequencies in the unread part compared with the read part | Correlation 0.94. Two samples of the read part give 0.89 ± 0.04; a different key would give 0.00 ± 0.20. The commonest symbol in both is E, at 19.0% and 17.8% | Excluded |
| The unread words are reversed or jumbled | 23 re-orderings of each unread stretch; anagram search over windows of 5 to 10 letters | As written 4.65, reversed 5.50, shuffled 5.65 (lower is more French-like). Anagrams found: 62, against 49 ± 11 by chance | Excluded |
| The unread letters are numbers or pointers into the recipe | 24 schemes: nth letter of the text, grid references, running keys, shifts by neighbouring letters, 19 keywords, 25 alphabet shifts | Unread letters as they stand score −12.88; shuffled −15.09; the best output of any scheme −13.65 | Excluded |
| Letters picked by a rule spell a message | 906 selections: letters by line position, diagonals, columns, every nth letter for n = 2 to 40, prime, square, triangular and Fibonacci positions, letters beside the odd marks | Best result in each family is at chance level (p = 0.99, 0.30, 0.39, 0.41, 0.70) | Excluded |
| Vowels and L, M, N, R stand for digits | Count of runs of five or more such letters | 17, against 22.9 ± 2.6 by chance; the longest runs are ordinary words | Excluded |
| The spacing or the odd marks carry a code | Gap widths measured; positions of non-key marks examined | Spacing uniform apart from one damaged spot; two of five odd marks are plain numerals | No support |

One general result explains why these tests fail together. The unread letters are themselves French-like: E is the commonest, and their order scores about 6 standard deviations above the same letters shuffled. Any scheme in which they are numbers, pointers or a second cipher would have to produce that by accident.

A control experiment gives the positive side of the case. Ordinary French, corrupted with 12% dot flips and 5% random letters, leaves an unreadable residue of 29% ± 12 with matching statistics. The cryptogram leaves 33 to 39%, depending on how strictly "readable" is defined.

## Looking for a location

No place, landmark, bearing, distance or coordinate appears anywhere in the text.

Around 1720 to 1730 a navigator could measure latitude at sea but not longitude, which had to wait for marine chronometers later in the century. A hiding place would therefore most likely be given as a latitude plus bearings and distances from named landmarks, in leagues, toises, feet or paces. The search looked for exactly those things.

- **Vocabulary.** 90 words were searched, allowing dot slips: trésor, argent, coffre, cache, nord, ouest, lieue, toise, pied, degré, latitude, anse, roche, rivière, caverne, arbre, pointe, ancre, navire, the number words from deux to mille, and the place names Mahé, Bourbon, Madagascar and Maurice. Hits: 0. Expected by chance in shuffled text: 0.2.
- **Numerals.** The writer draws numbers as numbers. The two 2s are the only numerals, and both count ingredients.
- **Letter-coded digits.** No excess of digit-like runs, as reported in the table above.
- **Subject matter.** Nothing in the readable 65% to 80% concerns the sea, a ship, a place or valuables.

The unread fifth cannot be ruled out word by word. It shares the letter statistics of the rest and sits inside the same recipes, between an ingredient and an instruction.

## Comparison with period charm books

The cryptogram is not copied from the *Petit Albert* as printed, but it belongs to the same family of texts.

The 1782 edition of the *Petit Albert* was checked online for nine motifs from the cryptogram; roughly the first 85% of each of its two pages was read.

| Motif in the cryptogram | In the *Petit Albert* |
| --- | --- |
| Hearts of a pair of pigeons | A love recipe uses a dove's heart |
| "Pour empêcher une femme …", with honey a few lines earlier | A recipe headed "Pour empêcher que la femme puisse paillarder" uses honey |
| A woman who wants a man's affection | Several recipes for being loved |
| Half-brooded eggs broken on the road | Not found |
| Pin or needle on the ear | Not found |
| A dog and dried dung | Not found |
| Wine to put a man to sleep | Not found in the part read |

A handwritten charm collection, or a different chapbook, is the likelier source. The *Grand Albert*, the *Dragon Rouge* and the *Poule Noire* have not been checked.

A period vocabulary did not unlock the four hard stretches either. A list of about 50,000 word forms was built from 11.3 million words of French dated 1600 to 1790 (the open FreEMmax corpus), and the search was repeated with it. The candidates did not change. That corpus is mostly literature, theatre and sermons, so folk-remedy terms are thin in it.

## What remains open, and the limits of this work

The evidence supports "a miscopied charm text with no hidden layer", but it does not prove a negative, and several readings are proposals.

- **Readings are not proofs.** A reading is accepted here when it is short, on-topic French and needs only dot or stroke slips. With enough freedom some French can always be found, which is why three confidence levels are kept apart.
- **Guesses were made looking at the letters.** For the context guesses, a good fit shows a word is possible with few slips. It does not show the word is right, and rival words often fit equally.
- **About a fifth is unread.** Most of lines 13 and 17 and four short stretches have no convincing reading. They need heavier damage than simple slips, or words missing from the lists used.
- **Not every glyph was checked at high zoom.** 383 of 522 were read at line scale only. A few more dot ambiguities may exist.
- **The scan is of a printed plate.** Loose specks cannot be told from print noise, so they were not treated as evidence.
- **Schemes not tested.** A key that changes every few symbols would be undetectable in a text this short. Theories that use the positions of letters on the page as a map or star chart were not tested.
- **The original is unseen.** Nothing here bears on physical features of a document nobody has produced, or on whether the plate is a faithful copy of it.
- **Prior work.** Some readings given here may already be in the French-language literature. That was not checked systematically.

Two things would move the question forward: a legible second copy to compare symbol by symbol, and the charm text the cryptogram was copied from.

## Materials and how to reproduce

Every result in this report comes from a short Python script run on the scan and on the transcription derived from it. The code, data and the output of every test are public at [github.com/jason-podwojski/la-buse-cryptogram](https://github.com/jason-podwojski/la-buse-cryptogram). One command, `python run_all.py`, rebuilds everything from the scan in about a minute; a run on Windows reproduced the figures of a run on Linux exactly.

| File | What it does |
| --- | --- |
| `results/La Buse symbol transcription.csv` | One row per mark: line, position, reading, key cell, dotted or not, how it was checked, notes |
| `results/La Buse symbol grid.png` | The figure in this report |
| `seg.py`, `glyphs.py`, `sym.py`, `read.py`, `dots.py`, `final.py` | Read the symbols from the scan and build the transcription |
| `grid.py` | Draws the figure; holds the readings at three confidence levels |
| `labuse.py` | Blind attack on the re-enciphered text |
| `repair.py`, `calib.py`, `tests.py` | Error model based on the key's geometry; splits the text into readable runs and residue; corrupted-French controls |
| `keys.py` | The 768 rearranged keys |
| `freq.py` | Symbol frequencies, read part against unread part |
| `scramble.py` | Reversal, block re-ordering and anagram tests |
| `refs.py` | Letters as numbers, pointers, grid references and running keys |
| `selection.py` | The 906 letter-selection rules |
| `hunt.py` | Reading checks, treasure vocabulary search, digit runs |
| `mend.py`, `ear.py`, `guess.py`, `phon.py` | Word search for the unread stretches: slips, by-ear spellings, period vocabulary, context guesses |
| `oldlex.py` | Builds the 1600 to 1790 word list from the FreEMmax corpus |
| `docs/working-log.md` | Working log of all sessions, including the approaches that failed |

French letter statistics come from the `wordfreq` package. The scripts need `numpy`, `opencv` and `Pillow`.

The analysis was carried out in one working day on 11 December 2026, with the code written and run by an AI assistant (Claude) under the author's direction.

## Sources

- Charles de La Roncière, *Le Flibustier mystérieux: histoire d'un trésor caché*, Paris, 1934. The plate and the first decryption.
- [Cryptogram of Olivier Levasseur](https://en.wikipedia.org/wiki/Cryptogram_of_Olivier_Levasseur), Wikipedia. Background and La Roncière's line-by-line text.
- [La Buse Cryptogram](https://cipherfoundation.org/?p=28), Cipher Foundation. A published transcription and the folk-remedy assessment.
- Nick Pelling, [La Buse's "Le Butin" pirate cipher, part 2](https://ciphermysteries.com/2013/04/20/la-buses-le-butins-pirate-cipher-part-2), Cipher Mysteries, 2013. Dot errors and the digit shapes.
- Nick Pelling, [La Buse's cryptogram and French love magic](https://ciphermysteries.com/2015/03/30/la-buses-cryptogram-and-french-love-magic), Cipher Mysteries, 2015. The love-charm reading and the evidence that the plate is a copy.
- [La Buse Cryptogram](https://sites.google.com/view/labuse). An alternative interpretation based on embedded symbols.
- [La Buse cipher notes](http://www.gjbath.com/Misc/LaBuse.htm), G. J. Bath. Character counts.
- *Secrets merveilleux de la magie naturelle et cabalistique du Petit Albert*, 1782 edition, online at Esoteric Archives: [part 1](https://www.esotericarchives.com/solomon/petitalb.htm), [part 2](https://www.esotericarchives.com/solomon/petital2.htm).
- [FreEMmax\_OA](https://github.com/FreEM-corpora/FreEMmax_OA), the open-access corpus of Early Modern French. Source of the period word list.
