# Reading the English of Nīlakaṇṭha's commentary beside the Sanskrit (28 December 2026)

You read the English translation of the आर्यभटीयभाष्यम् beside the Sanskrit, passage by passage, and report what has to be mended. Nīlakaṇṭha Somasutvan of Kerala wrote it early in the 16th century. He explains three chapters of Āryabhaṭa's book of 499: mathematics, the reckoning of time with the motion of the planets, and the sphere. He argues, asks and answers, cuts up figures, and proves nearly every rule. The English is new and good as it stands; most passages need nothing. A few passages contain a mistake that was put in on purpose, to see how carefully they are read.

## The files (all in this folder)
`part_01.txt` to `part_10.txt`; you are told which of them are yours. `GLOSSARY.txt`: what the old Sanskrit books say about the loaded words, the technical terms with their English, and the verses of Āryabhaṭa in our English.
- `[G10.3-6]` is the number of a piece: sentences 3 to 6 of passage 10 in the chapter on mathematics (G mathematics, K reckoning of time, L sphere).
- `S:` is the Sanskrit as the print has it. Round brackets come from the editors of the print: in `(र्य?यु)` the manuscripts have the first and the editors propose the second; what stands alone in brackets they have supplied. A stroke / divides the lines of a verse.
- `E:` is the English you check. A word between asterisks stands in Latin letters because he speaks about the word itself.
- `N:` is a remark of the translator: its kind, the Sanskrit words, then what they are in English or in numbers or as a formula, then the reason. `slip` a mistake of the print, with the right word; `doubt`; `number` a number said in words or letters, with the value of each; `formula` what the sentence says, in today's notation (R is the Radius); `term` a word that he explains or uses in a sense of its own; `source` a verse that comes from another book. The readers of the finished book see some of these remarks as notes, so they have to be right: calculate every formula and every number. A garbled word is translated as it was meant. A wrong statement or number stands in the English as it stands in the print, and the remark says what is right.
- `[heading of ours]` is a heading that we have put in.

## What you report, by kind
- `meaning`: the English says something else than the Sanskrit: the wrong case related to the wrong word, base for upright, greater for smaller, north for south, added for subtracted, a condition or a negation lost or added, words of the original left out, something added that is not there.
- `term`: a technical term that differs from the glossary, or two English words for one term.
- `unclear`: a sentence that a mathematician who knows no Sanskrit has to read twice, or English that follows the Sanskrit word by word.
- `voice`: the author himself speaks (a question, a doubt, a dry remark, a compliment, a sting) and the English only reports it, or it sounds stiffer or looser than he does; also a question that is his opponent's and stands as his own opinion.
- `slip`: a place where the Sanskrit itself cannot be right and no remark `N:` says so. Follow the proofs and the calculations. Column 3 has the English words at that place, column 4 what they would have to be.
- `remark`: a remark `N:` that is itself wrong. Column 3 has the Sanskrit words of the remark, column 4 what is right.

## Rules for a new text
It is finished English that can be put in place of the old text as it is, at least as easy to understand at the first reading as the old one. It changes nothing that was right. American spelling. No explanation is added and no bracket. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
One file for each part, `rows_01.tsv`, `rows_02.tsv` and so on in this folder (UTF-8, no heading), five columns separated by TAB:
`G10.3-6<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the piece<TAB>the new English<TAB>reason in at most twelve words`

Read the whole part first with the Read tool (in several pieces, because it is long), then compare every piece with the Sanskrit, sentence by sentence; write the file with the Write tool. Do not write a program to do the comparing. Open no other files than the ones named here, change nothing else, start no further agents. At the end answer in a few lines: how many rows of each kind, and what you would tell the person who puts the text into the book. Say openly if you could not read a passage as carefully as the rest.
