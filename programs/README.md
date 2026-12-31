# The programs of Nīlakaṇṭha's commentary

They stand here as they were used, with the paths taken out, so that the books can be made again from the data. They need Python 3; the Devanagari needs `fontTools` and `uharfbuzz` and the font file `Shobhika-Regular` ([Shobhika](https://github.com/Sandhi-IITBombay/Shobhika)).

- `tr/units.py` divides the typed pages into 95 passages with numbered sentences (`tr/units.json`). `tr/terms.py` has the word list that the translator had, `tr/quotes.py` the sentences of the old books, `tr/verses.py` the settled English of Āryabhaṭa's verses.
- `tr/req.py` writes the requests for the translator, `tr/take.py` takes the answers in and checks that every sentence is there once and in order. `tr/read.py` prepares the reading with planted mistakes and counts what was found.
- `tr/numerals.py` reads numbers written in words for things and in letters, `tr/madhava.py` calculates Mādhava's Sines, `tr/books.py` finds the books from which a verse is quoted.
- `tr/decide.py` turns the findings of the readers and our own corrections into `edits.tsv`; `tr/choose.py` says which remarks of the translator the reader sees, and in which words.
- The eclipses and the meetings of planets are calculated in the folder [sky](../sky/) of this repository.
- `tr/manuscripts.tsv` has the places of volume III where the text goes back to the word of the manuscripts.
- `tr/edit.py` joins the translation with the corrections and notes of the lists `edits.tsv`, `slips.tsv`, `notes_say.tsv`, and `notes_own.tsv` (`tr/final.json`, `tr/notes.json`, `tr/units_final.json`).
- `book/make_book.py` writes the LaTeX and sets both books with pdfLaTeX; `book/back.py` and `book/words.py` have the pages before and after the text, `book/readings.py` the readings of the editors, `book/deva_tex.py` the Devanagari.

- `glossary/words_1.txt` to `words_3.txt` have the words with their witnesses, and `glossary/check_words.py` looks every quotation up in its text (the texts themselves are not here). `glossary/text.tsv`, `notes.tsv`, `notes_words.tsv`, and `everywhere.tsv` have the changes that the glossary and the readings after it made in the English; `glossary/apply.py` puts them in. `glossary/printed.py` makes the glossary of the book.

After a change: `python tr/edit.py`, `python glossary/apply.py base`, `python glossary/apply.py`, then `python book/make_book.py`.

Programs by Claude Opus 5.6 (Anthropic) at effort max.
