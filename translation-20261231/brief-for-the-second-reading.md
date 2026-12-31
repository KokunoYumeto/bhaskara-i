# Two English versions of Bhāskara I beside the Sanskrit (31 December 2026)

In 629 Bhāskara explained the *Āryabhaṭīya*, the book that Āryabhaṭa had written in 499. From L06.26 on his own text is lost, and an abridgment by Someśvara takes its place. Our English of the whole is finished and has been read once beside the Sanskrit. Now a second English has turned up, made by a machine (Gemini 3.8 Flash) for the library Pramāṇa, passage by passage and never revised. Somebody who had translated the same sentences without knowing ours may have understood a place better. You find these places.

## The files (folder `beside_read/`)
`part_1.txt` to `part_8.txt`; you are told which one is yours.
- `[G10.3-6]`: sentences 3 to 6 of passage 10 (A first chapter, G mathematics, K reckoning of time, L sphere).
- `S:` the Sanskrit of the edition of 1976. What stands in square brackets the editor supplied. `/` divides the lines of a verse. Numbers in braces stood one above the other: `{६|१|४}` is 6 1/4. A small ring behind a number is a minus.
- `E:` our English.
- `M:` the machine English. It is cut in other places than ours: a piece of it stands at the first of our pieces that it touches and may cover the next ones too. `¶` parts two of its pieces. Where there is no `M:`, look at the one before.
A few of our pieces contain a mistake that was put in on purpose, to see how carefully the two were compared.

## What you do
Go through your part piece by piece. Where `E` and `M` say different things, look at the Sanskrit and decide. The Sanskrit decides, never the number of versions that agree.

## What you report, by kind
- `meaning`: ours says something else than the Sanskrit (a wrong case, a wrong subject, a lost or added negation or condition, a number, a direction, greater for smaller, the opponent's view given as his own, words left out or added).
- `better`: ours is not wrong, but the other version shows a sense that is clearly the more fitting one, or that our words hide from the reader.
- `theirs`: the machine English is clearly wrong and ours is right. Only the most telling ones, at most eight for your part; column 3 its words, column 4 what the Sanskrit says. We need them to describe fairly how the two stand to each other.
Matters of taste, other words for the same thing, a stiffer or a freer sentence: nothing of this is reported. Our English follows a word list that was settled from his own explanations; a technical word that is merely another than theirs is no finding.

## A new text for ours
It is finished English that can take the place of the old words as it is, natural and easy to understand at the first reading. It changes nothing that was right. American spelling. No explanation is put into the text and no bracket. If you are not sure that ours is wrong, leave it out or say in column 5 what the doubt is.

## Your answer
`rows_N.tsv` in the same folder (N is the number of your part; UTF-8, no heading), five columns separated by TAB:
`G10.3-6<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the piece<TAB>the new English<TAB>reason in at most twenty words, with the Sanskrit word on which it rests`

Read the whole part with the Read tool, in several pieces, because it is long. Write the rows as you go, not only at the end. Open no other files of this project, change nothing else, start no further helpers. At the end answer in a few lines: how many rows of each kind, in how many places about the two differ in sense at all, how good the machine English is on the whole (with one or two examples), and whether there were passages that you could not compare as carefully as the rest.
