# Reading the English of Bhāskara I beside the Sanskrit (31 December 2026)

In 629 Bhāskara explained the *Āryabhaṭīya*, the book of 121 verses that Āryabhaṭa had written in 499. It is the oldest Indian commentary on mathematics and astronomy that we have. He asks and answers, argues with opponents, takes words apart like a grammarian, and lets examples do the teaching. From the middle of the commentary on verse 6 of the last chapter (L06.26) his own text is lost, and an abridgment by Someśvara (eleventh century) takes its place.

You read the English beside the Sanskrit, sentence by sentence, and report what has to be mended. The English is good as it stands; most passages need nothing. A few contain a mistake that was put in on purpose, to see how carefully they are read.

## The files (folder `read/`)
`part_01.txt` to `part_12.txt`; you are told which one is yours. `GLOSSARY.txt`: the English of the words; read it first.
- `[G10.3-6]`: sentences 3 to 6 of passage 10 (A first chapter, G mathematics, K reckoning of time, L sphere).
- `S:` the Sanskrit of the edition of 1976. What stands in square brackets the editor of 1976 supplied. `/` divides the lines of a verse.
- `E:` the English you check. Words between asterisks stand in Latin letters because he speaks about the word itself.
- Numbers in braces stood one above the other on his board: `{६|१|४}` is 6 above 1 above 4, that is 6 1/4; `│` stands between groups. A small ring behind a number, `१°`, is a minus.
- `[heading of ours]` is a heading that we put in. `figure:` is a drawing, described by us; you need not check it.

## What you report, by kind
- `meaning`: the English says something else than the Sanskrit: a case related to the wrong word, base for upright, greater for smaller, north for south, added for subtracted, a condition or a negation lost or added, words of the original left out, something added that is not there, the opponent's view given as his own.
- `term`: a word that differs from the glossary, or two English words for one technical term.
- `unclear`: a sentence that a reader who knows mathematics but no Sanskrit has to read twice, or English that follows the Sanskrit word by word.
- `voice`: the English is stiffer or looser than he is, or loses a joke, a sting, a compliment, a picture.
- `slip`: the Sanskrit itself cannot be right. **Calculate every example and every number again.** Column 3: the English words there; column 4: what they would have to be; column 5: why.
- `setting`: after न्यासः or स्थापना the English describes in words how the numbers stood ("Set down 7 above 9 and 100 above 80."). Replace that by the setting itself, in braces with our figures, exactly as in the Sanskrit: `Setting out: {7|9} {100|80}.` Mixed numbers too: `{6|1|4}`. What the editor of 1976 supplied is given without his brackets. A zero that means a number not yet known is written `○`; a real zero is `0`. Everywhere else fractions stay as they are, 25/4 or 6 1/4.
- `note`: something a reader of today needs to be told in a sentence or two, and which is true beyond doubt: where a quoted verse or sentence comes from (*Mahābhāṣya*, *Bhagavadgītā*, a sūtra of Pāṇini with its number, Manu, a gṛhyasūtra), who or what is meant (a person, a school, a place, a game, a plant, a measure and its size), why a step is taken that looks strange, what an allusion or a play on words is, today's formula for a rule where the words are hard to follow. Column 3: the English words on which the note hangs; column 4: the text of the note, plain and short; column 5: how you know. If you are not sure of a source, say so in column 5 or leave the note out. Perhaps ten to thirty for a part.

## Rules for a new text
It is finished English that can take the place of the old words as it is, at least as easy to understand at the first reading. It changes nothing that was right. American spelling, his tone. No explanation is put into the text and no bracket. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
`rows_NN.tsv` in the same folder (NN is the number of your part; UTF-8, no heading), five columns separated by TAB:
`G10.3-6<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the piece<TAB>the new English<TAB>reason in at most fifteen words`

Read the glossary and then the whole part with the Read tool (in several pieces, because it is long). Compare every piece with the Sanskrit, sentence by sentence. For the calculations you may write small programs, in your own folder `bha_NN/`. Write the rows as you go, not only at the end. Open no other files of this project, change nothing else, start no further helpers. At the end answer in a few lines: how many rows of each kind, which examples did not come out right, and what you would tell the person who makes the book. Say openly if you could not read a passage as carefully as the rest.
