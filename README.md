# आर्यभटीयभाष्यम् · Nīlakaṇṭha's commentary on the *Āryabhaṭīya* (early sixteenth century)

> **How the English was checked.** GPT-6.2 Sol translated the book in December 2026, and Claude Opus 5.6 read the whole of it beside the Sanskrit. On 29 December 2026 the words for gods, rites, and the world were revised; every passage changed in this was read against the Sanskrit once more, and so were 22 passages drawn at random, about 2,300 words, in which one small inaccuracy was found and corrected. It has not yet been fully reviewed by a person who reads Sanskrit. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/nilakantha/issues).

[PDF, Sanskrit and English](nilakantha-aryabhatiyabhashya-sa-en.pdf), 780 pages · [PDF, English](nilakantha-aryabhatiyabhashya-en.pdf), 500 pages · on Hexagon: [2612.11696](https://hexagonmath.org/abs/2612.11696)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Nilakantha_Commentary_on_the_Aryabhatiya_Sanskrit_and_English.epub) (EPUB, 1.2 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Nilakantha_Commentary_on_the_Aryabhatiya_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

About the year 500 Āryabhaṭa put the mathematics and the astronomy of his time into 108 verses. A thousand years later, in Kerala, Nīlakaṇṭha Somasutvan (born in 1444) explained them sentence by sentence, because he wanted his readers to see why the rules are right. This is the whole commentary, in Sanskrit and in English: the chapters on mathematics, on the reckoning of time with the motion of the planets, and on the sphere.

The English stands first, whole, in one column and without footnotes; Āryabhaṭa's verses stand in it in Sanskrit and in Latin letters too. After it come the notes, his rules in today's notation, and the glossary, and then the whole Sanskrit text. A small label beside a paragraph leads to its notes and formulas, and the page numbers of the print, in the left margin, lead from the English to the Sanskrit and back. (Until 29 December 2026 the two languages stood side by side, with notes at the foot of the page. That was hard to read.)

**Earlier translations.** Āryabhaṭa's verses have long been in English: the whole *Āryabhaṭīya* since P. C. Sengupta (1927) and W. E. Clark (1930), and with the old commentators at hand since K. S. Shukla and K. V. Sarma (1976); an English version with Parameśvara's commentary, made by AI from the edition of 1874, stands in [Source Library](https://sourcelibrary.org/book/aryabhatiya-with-the-bhatadipika-commentary-aryabhata), and an unrevised machine translation of the verses (Gemini 3.8 Flash, October 2026) in the library [Pramāṇa](https://indike.org/pramana/). Of Nīlakaṇṭha's commentary we know of no older translation of the whole. Parts have been translated: by Michio Yano ([1969](https://doi.org/10.4259/ibk.18.402), in Japanese) the problem of the two bamboos with its solution; by K. V. Sarma (in *Indian Astronomy: A Source-Book*, 1985) the verses of Parameśvara on his eclipses, which Nīlakaṇṭha quotes, and Mādhava's rule for the Sines; by K. Ramasubramanian and M. D. Srinivas (2010) from what he says about roots, the circumference, and the endless series; by K. Mahesh, D. G. Sooryanarayan, and K. Ramasubramanian (2021) proofs in which figures are cut apart; by Kim Plofker (2007) a part of the proof for the sum of cubes. When our English was finished, every verse was read beside Clark, beside Shukla and Sarma, and beside the machine translation, and the passages of 1969, 1985, and 2010 beside ours. They agree nearly everywhere; notes in the book say where Nīlakaṇṭha reads or explains a verse differently. The translations of 1927, 2007, and 2021 we could not compare, because we had no readable copy, and that of Source Library we have not compared yet.

Some places to begin with, by the passages of `commentary.jsonl`:

| Passage | |
|---|---|
| G10 | The circumference of a circle. That no measure goes into both the diameter and the circumference without a remainder, which he states without a proof, and Mādhava's number for the circle, right to eleven places. |
| G12 | The Sines out of their differences, and Mādhava's 24 Sines. We calculated them again: [the table](madhava-24-sines.tsv). |
| G17 | A quarter, a quarter of that quarter, and so on without end make a third. |
| G21, G22 | Piles of numbers, squares, and cubes, laid together like bricks until one sees their sum. |
| G13 | Why down is where heavy things fall, and why the Earth is round. |
| L09 | The boat on the river, and whether the Earth turns or the stars. |
| L47 | How Parameśvara watched the sky for fifty-five years, and why everybody should test the numbers before teaching them. The days of thirteen eclipses, of one that did not come, and of eleven meetings of planets stand there, from 1384 to 1498. [The table](observations.tsv) sets them beside positions from JPL Horizons ([the calculation](sky/)). Three day numbers had to be changed first, and not everything that was observed fits; the table says where. |

The eclipses had been calculated before by K. Chandra Hari (2003), with the same dates, and the four meetings of planets that Nīlakaṇṭha saw himself by Michio Yano (2019). Until 31 December 2026 our table gave heights of the Sun and the Moon that were 6 to 9 degrees wrong, because right ascensions for the equinox of 2000 had been combined with the sidereal time of the day; it is calculated anew.

Verses 15 to 26 of the first chapter are explained by Nārāyaṇa, the head of the Nambudiri Brahmins. Nīlakaṇṭha had shown him the reasons when he was young, had got him to write them down, and put his commentary into his own.

## Where the Sanskrit comes from

From the Trivandrum print: *The Āryabhaṭīya of Āryabhaṭācārya with the Bhāṣya of Nīlakaṇṭha Somasutvan*, parts 1 and 2 edited by K. Sāmbaśiva Śāstrī, part 3 by Suranad Kunjan Pillai, Trivandrum Sanskrit Series 101, 110, and 185, 1930, 1931, and 1957. The scans are in the Internet Archive ([volume I](https://archive.org/details/aryabhatiya-bhashya-of-gargyakerala-nilakantha-somasutvan-ed.-samabasiva-sastri-), [volume II](https://archive.org/details/aryabhatiyabhashyaofgargyakeralanilakanthasamabasivasastrik.vol2universityoftravancore110_464_G), [volume III](https://archive.org/details/aryabhatiyabhashyaofgargyakeralanilakanthasuranandkunjanpillaivol3universityoftravancore185_204_)).

1. **Typed twice.** Claude Opus 5.6 and Claude Sonnet 5.6 (Anthropic, both at effort low) typed all 408 pages, each without the other's work. What they were told: [the brief](reading/brief-for-the-readers.md), [the notation](reading/notation.md).
2. **Compared.** The two differ in 353 words, apart from spaces and the numbers of footnotes. Claude Opus 5.6 (effort medium) looked each of them up in the scan: [the places and the decisions](reading/decisions-on-the-print.tsv), [the brief](reading/brief-for-the-differences.md). At 24 places a letter of the print was worn or blotted in this scan. On 2 January 2027 Claude Opus 5.6 (effort max) looked them up in a second scan of each volume ([I](https://archive.org/details/TSS101AryabhatiyaWithTheCommentaryOfNilakantaSomasutvanPart1KSSastri1930_201809), [II](https://archive.org/details/TSS110AryabhatiyaWithTheCommentaryOfNilakantaSomasutvanPart2KSSastri1931_201809), [III](https://archive.org/details/atoe_the-aryabhatiyam-by-aryabhata-bhasya-nilakantha-somasutvan-suranad-kunjan-p_202511)); all could be read, and no word of the text changed: [the places](reading/worn-letters.tsv).
3. **The readings of the editors.** Where the manuscripts seemed wrong to them, the editors put their own reading in brackets. In the first two volumes the book has the reading of the editor. In the third volume it has the word of the manuscripts, and at two of the nine places a correction of our own ([the places](programs/tr/manuscripts.tsv)). [readings.tsv](readings.tsv) has every place with the words of the manuscripts, and also the slips of the print that we corrected ourselves.

At two places in the first chapter something is lost, in the manuscripts too: at the end of what is said on verse 16, and from the end of verse 18 to the beginning of verse 20.

**The English.** How it was made, with the whole instruction, every change, and the tests of the reading: [translation-20261228](translation-20261228/). On 29 December 2026 the words for the gods, the ages, the rites, and the like were chosen anew, after Nīlakaṇṭha himself and the old commentators, and the whole English was gone through again with them: [glossary](glossary/).

The translator did not have the earlier translations; what comparing them gave is said at the top of this page and in the book.

**Older dictionaries and translations.** For some of them the authors state an aim that bears on how they translated. They are not taken as an authority here; their renderings are checked against the Sanskrit like any others. [Which works, and what their authors say](OLDER_WORKS.md).

## The files

| File | Content |
|---|---|
| `commentary.jsonl` | The whole book in its order, one piece a line: passage, chapter, verses, numbers of the first and the last sentence, kind (verse of Āryabhaṭa, other verse, prose, heading), page of the print, Sanskrit, English, source of a quoted verse, notes. |
| `passages.tsv` | The 95 passages with their titles and pages. G is the chapter on mathematics, K the reckoning of time, L the sphere. |
| `verses-of-aryabhata.tsv` | The 108 verses alone, in Sanskrit, in Latin letters, and in English, numbered as in the *Āryabhaṭīya*. |
| `verses-in-two-commentaries.tsv` | The same verses as they stand in the commentary of [Bhāskara I](https://github.com/KokunoYumeto/bhaskara-i) (629; from 4.7 on after Someśvara) and in this one, with the words that differ and the English of both books. In 31 of the 108 verses the two have other words. |
| `glossary/` | The words of his world, from brahman to the battles of planets: what he himself and the old commentators say about each, and the English chosen after them. With every quotation, its place, and every change this made in the English. |
| `glossary.tsv` | The technical words in Devanagari and in Latin letters, with our English and remarks. |
| `quotations.tsv` | Sentences from old books, and from this one, that say what some of the technical words mean, in Sanskrit and English. |
| `quoted-verses.tsv` | The verses that he quotes or has made himself, and the book each comes from, where it was found. |
| `observations.tsv` | What Parameśvara and Nīlakaṇṭha saw in the sky, beside today’s calculation. The program is `programs/tr/sky.py`. |
| `madhava-24-sines.tsv` | Mādhava's 24 Sines: the words, the numbers in them, and the exact values. |
| `readings.tsv` | The readings of the editors and of the manuscripts. |
| `OLDER_WORKS.md` | Older dictionaries and translations: how far we rely on them, with the pages. |
| `text/` | The pages as they stand in the print, line by line. `# ` marks a verse of Āryabhaṭa, `> ` a verse that is quoted, `¶` a new paragraph. In `(X?Y)` the manuscripts have X and the editors propose Y; what stands alone in brackets they supplied. |
| `reading/` | How the Sanskrit was read. |
| `translation-20261228/` | How the English was made. |
| `reader/` | The LaTeX of the two books, `nila-sa-en.tex` and `nila-en.tex`, for pdfLaTeX. `page.tex` has the layout. The Devanagari is drawn from `sa-glyphs.tex`, so no font for it is needed. |
| `programs/` | The programs, with their data. |

## Please check us

Nobody behind this edition is an expert on Sanskrit or on Indian astronomy. It was made by a person who checks whether things make sense, and by AI models that know something about both. If you know these texts and see something that is wrong, a word that should be chosen differently, or a better way to do all this, please tell us in an [issue](https://github.com/KokunoYumeto/nilakantha/issues). A line is enough, and it need not be polite.

The glossary above all can be checked piece by piece: [glossary/witnesses.tsv](glossary/witnesses.tsv) has every old sentence on which the choice of a loaded word rests, with the place where one can look it up, and `glossary.tsv` has the technical words. It is not a list for this book alone. The same words occur in [Brahmagupta’s two books](https://github.com/KokunoYumeto/brahmagupta), and [this page](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/sanskrit.md) shows them side by side, with the reason where the English differs.

## To translate the book into another language

Start from `commentary.jsonl`. Make a glossary in your language first, from `glossary/`, `glossary.tsv`, and `quotations.tsv`: go by what the old authors say, and not by our English. Put it in place of the word list in [the instruction](translation-20261228/instruction.txt), and change the name of the language there. Translate Āryabhaṭa's verses first, with [their own instruction](translation-20261228/instruction-for-the-verses.txt): the commentary takes them apart word by word, and its words have to be the same. Give the translator whole passages, through a batch API if there is one. Then compare every sentence with the Sanskrit.

## Rights

**The Sanskrit text.** Nīlakaṇṭha and Nārāyaṇa died in the sixteenth century, and Āryabhaṭa lived a thousand years before them. Their words are in the public domain, and printing them from manuscripts gave nobody a right in them that still lasts. The introductions, the footnotes, and the lists of variants of the editors are left out. Of the editors' own readings, those of K. Sāmbaśiva Śāstrī in the volumes of 1930 and 1931 are used, nearly always a letter or a single word; [readings.tsv](readings.tsv) names every one beside the words of the manuscripts. From the volume of 1957 no reading of its editor is taken over.

In the European Union a critical edition of a work in the public domain can be protected for at most thirty years after it appears ([Directive 2006/116/EC](https://eur-lex.europa.eu/eli/dir/2006/116/oj), article 5). The volumes of 1930 and 1931 were "published under the authority of the Government of Her Highness the Maharani Regent of Travancore"; in India the rights in a government publication last sixty years from the year after it appears (Copyright Act 1957, section 28), here until the end of 1990 and 1991. So nothing was left that could have been restored in the United States on 1 January 1996.

The prints were read in scans at the Internet Archive and typed anew. No picture and no machine text of the scans is reproduced here. The scan of volume I is offered there under CC BY-NC-ND 4.0, those of volumes II and III under CC0; such a license can only cover what the person who gives it has made, not the old text that is read in the scan.

**Our part.** Where we hold rights in the AI-produced transcription, translation, notes, and typesetting, they are dedicated to the public domain under [CC0 1.0](LICENSE). The outlines in `reader/sa-glyphs.tex` are those of the font [Shobhika](https://github.com/Sandhi-IITBombay/Shobhika) (SIL Open Font License 1.1). This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open an [issue](https://github.com/KokunoYumeto/nilakantha/issues) and we will take it down.

Coordination: Floris Alderliefste.
