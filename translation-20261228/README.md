# How the English of Nīlakaṇṭha's commentary was made

GPT-6.2 Sol (OpenAI, reasoning effort max) translated the whole book from the Sanskrit on 28 December 2026: 71,175 words of Sanskrit in 95 passages, 212,769 words of English. Everything went through the batch API, and all of it together cost $8.8.

1. **The verses.** First came Āryabhaṭa's 108 verses alone, because Nīlakaṇṭha takes them apart word by word, so their English must be settled before that of the commentary. The translator had what Nīlakaṇṭha says about each verse beside it. Claude Opus 5.6 (Anthropic, effort max) then went through them with the commentary and settled the wording.
2. **A trial.** Five passages, 2,192 words, were translated and read; the instruction was made clearer after that.
3. **The commentary.** Whole passages with numbered sentences, in 31 requests. The translator had the prompt that we use for old works since 24 December 2026, what the old Sanskrit books and Nīlakaṇṭha himself say about the loaded words, the glossary, the settled verses, and rules. All of this is in [instruction.txt](instruction.txt). It was asked to say where the text cannot be right, and to join and divide sentences only where English needs it, with the numbers of the Sanskrit sentences at every piece.

Then came the readings:

1. Claude Opus 5.6 (effort medium) read the English beside the Sanskrit from beginning to end on 29 December, in ten shares, each with a fresh start. To see how closely it reads, 90 places had been changed in its copy. It found 84. It also named 192 other places.
2. Claude Opus 5.6 (effort max) decided each of these places with the Sanskrit, and looked up every slip of the print in the scan. It worked out the formulas and the numbers in letters again, read once more the passages that the README names and the difficult verses on the elements of the planets, and wrote the notes. It did not read the whole English a second time.
3. The eclipses and the meetings of planets that the text reports were calculated with the ephemerides of today. The calculation corrected the translation in one place and showed wrong words in the print: one of them was then found, as we had read it, in the book from which Nīlakaṇṭha quotes, and another had been put right by Michio Yano in 2019.

**The words, gone through again.** The word list that the translator had was not good enough. For the gods, the worlds, the ages, and the rites it had words of our own that no old commentator supports, and other words had been left in Sanskrit without a reason. On 29 December Claude Opus 5.6 (effort max) made a new glossary from what Nīlakaṇṭha himself and the commentators say, and went through the English again with it: [glossary/](../glossary/) has the quotations and every change. Then three fresh readers, Claude Opus 5.6 at effort high, read the passages that had been changed: one those of the first two chapters (122) and one those of the third (130) beside the Sanskrit, and one all 463 changed pieces with their notes as somebody who knows no Sanskrit. Of the 13 mistakes that had been put into their copies they found all 13. They also named 232 other places, and each was decided at effort max. The third of them found most: a sentence that nobody could follow turned out twice to be a wrong translation. The instruction below still has the old list, because that is what the translator was told.

**31 December 2026.** The verses were compared with those in the commentary of Bhāskara I, letter by letter, and their meter was checked by program. That showed three more misprints of the old print (3.24, 3.25, 4.43) and one mistake of our typing (2.20). In the English, *caradala* is now the ascensional difference and not half of it, because Nīlakaṇṭha himself says which time he means (4.27); the *ayana* of the Moon and the planets is their northward or southward course; and the names of the quadrilaterals (2.8, 2.13) follow the sides, as he says. Four notes are new, among them one on George Thibaut, who in 1875 asked how Baudhāyana had found his value for the diagonal of a square and supposed what Nīlakaṇṭha explains. The book has a wider page and larger letters.

| File | Content |
|---|---|
| `instruction.txt` | What the translator was told. |
| `instruction-for-the-verses.txt` | The same for Āryabhaṭa's verses. |
| `verses-as-returned.jsonl` | The verses as the model gave them. |
| `english-as-returned.jsonl` | The commentary as the model gave it, one piece a line. |
| `changes.tsv` | What was changed after that: the words before and after. |
| `notes-of-the-translator.tsv` | Its remarks: `slip` a mistake of the text, `term` the choice of a word, `doubt` a doubt, `formula` a statement in today's notation, `number` a number written in words for things or letters, `source` a verse that it recognized. |
| `brief-for-the-reader.md` | What the reader of the finished English was told. |
| `test-with-planted-changes.tsv` | The places that had been changed in the reader's copy, and which of them were found. |
| `findings-of-the-reader.tsv` | What the reader found besides. |

The corrections themselves, with a reason for each, are in `programs/tr/edits.tsv` (English) and `programs/tr/slips.tsv` (Sanskrit), and those of the glossary in `glossary/changes.tsv`.

The places are those of `commentary.jsonl`: passage and sentence.
