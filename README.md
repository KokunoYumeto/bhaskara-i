# आर्यभटीयभाष्यम् · Bhāskara I, commentary on the *Āryabhaṭīya* (629)

> **How the English was checked.** GPT-6.2 Sol translated the whole from the Sanskrit on 29 December 2026. Twelve readers (Claude Opus 5.6, effort high) read it sentence by sentence beside the Sanskrit and calculated every example again; 108 mistakes had been hidden in their copies to measure the reading, and they found 106. Then it was compared with a machine translation in the library Pramāṇa and with what is open of Agathe Keller's work. These readings changed 684 places. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/bhaskara-i/issues).

[PDF, Sanskrit and English](bhaskara-i-aryabhatiyabhashya-sa-en.pdf), 495 pages

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Bhaskara_I_Commentary_on_the_Aryabhatiya_Sanskrit_and_English.epub) (EPUB, 1.2 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Bhaskara_I_Commentary_on_the_Aryabhatiya_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

In the year 499 Āryabhaṭa put the mathematics and the astronomy of his time into 121 verses, so short that hardly one of them can be used without a teacher. In 629 Bhāskara became that teacher. He takes every verse apart word by word, lets somebody object, answers, and then calculates: with a hawk and a mouse, a lotus flower in the wind, merchants and their saffron, and planets that have to come back to the same place on a given day of the week. It is the oldest explanation of the *Āryabhaṭīya* that has come down to us. (The Bhāskara of the *Līlāvatī* lived five hundred years later.)

All the manuscripts break off in the sixth verse of the last chapter. From there on the text is that of Someśvara, who took what is best from Bhāskara's commentary and made a shorter one.

The English stands first, whole and without footnotes, with Āryabhaṭa's verses in Sanskrit, in Latin letters, and in English. After it come 471 notes, the glossary, the whole Sanskrit text, and the readings. The page numbers of the print, in the margin, lead from one language to the other.

Some places to begin with, by the passages of `commentary.tsv`:

| Passage | |
|---|---|
| A02 | How Āryabhaṭa writes numbers with letters, and what the science of the stars is good for |
| G09 | How to check the area of any figure: lay it out as a rectangle |
| G10 | Why the circumference of a circle can only be given as “close,” and why the root of ten is wrong |
| G11, G12 | The Sines, read from a drawing and from their differences |
| G17 | The hawk and the mouse, the broken bamboo, the lotus, the heron and the fish |
| G30 | A bead whose price nobody knows |
| G32 | The grinding: a whole number from its remainders, 26 examples, and the results for all planets in 91 verses |
| K02 | Sixty heavy syllables, or six breaths of a yogi: how long is a vināḍikā? |
| K10 | Āryabhaṭa was 23 when 3,600 years of the Kali age had passed |
| L01 | How to build a sphere of wood and bamboo |
| L05 | Where the light of the Moon comes from |
| L06 | Why the Earth does not fall, and what “down” means |
| L09 | The boat on the river, and whether the Earth turns |

A is the chapter in gītī verses with the numbers of the planets, G the mathematics, K the reckoning of time, L the sphere.

## Who worked on this text before

- **Agathe Keller** translated the commentary on the chapter on mathematics into English: *Expounding the Mathematical Seed*, two volumes, Birkhäuser 2006, after her dissertation ([Paris 2000](https://shs.hal.science/halshs-00006349), in French, made with the help of Takao Hayashi). In 2014 she translated the 91 verses at the end of the chapter (*Indian Journal of History of Science* 49, no. 2). The book of 2006 is not open and could not be read, except for the supplement on the grinding. Her dissertation (the study volume) and five papers were read beside our English, 497 passages; that changed 45 places. On the same day her words for the technical terms, and her reasons for them, were set beside ours one by one: *karaṇī* is no longer “surd” here, since Bhāskara uses it for the root of 144 as well, the sum of the sums is a “solid pile,” and *mati* is a number found by thinking; the glossary gives what she explains. What this edition says about the drawings in the manuscripts comes from her “Making Diagrams Speak” (*Historia Mathematica* 32, 2005).
- **Peng Lu** translated the passage on building the sphere ([History of Science in South Asia 3, 2015](https://doi.org/10.18732/h2mw2w)).
- **Michio Yano** explained why Someśvara takes the reversed Sine in 4.45 ([1978](https://doi.org/10.4259/ibk.26.1046)).
- **Gemini 3.8 Flash** translated nearly the whole by machine for the library [Pramāṇa](https://indike.org/pramana/) (6 October 2026, unrevised, free of rights). It was found after our English was finished and then read beside it from beginning to end.
- Āryabhaṭa's own verses: Léon Rodet (1879, the mathematics, in French), G. R. Kaye (1908, the mathematics), P. C. Sengupta (1927), W. E. Clark (1930; read beside ours), K. S. Shukla and K. V. Sarma (1976), and with the commentary of Parameśvara, by AI, in [Source Library](https://sourcelibrary.org/book/aryabhatiya-with-the-bhatadipika-commentary-aryabhata).

No other English translation of the whole commentary is known to us (searched on 30 and 31 December 2026).

## What is here

| File | |
|---|---|
| [commentary.tsv](commentary.tsv) | the whole book in its order: sentence numbers, passage, verses, kind (verse of Āryabhaṭa, other verse, prose, heading, colophon, drawing), page of the print, Sanskrit, English. `{6\|1\|4}` is a stack of numbers as on his board, 6 1/4; a small ring `°` behind a number takes it away; ` / ` divides the lines of a verse. The other files name places by these sentence numbers: G19.15 is sentence 15 of passage G19 |
| [passages.tsv](passages.tsv) | the 119 passages with their titles and pages |
| [verses-of-aryabhata.tsv](verses-of-aryabhata.tsv) | Āryabhaṭa's verses alone, in Sanskrit, in Latin letters, and in English |
| [verses-in-two-commentaries.tsv](verses-in-two-commentaries.tsv) | the 108 verses of the last three chapters as they stand here (from 4.7 on after Someśvara) and in [Nīlakaṇṭha's commentary](https://github.com/KokunoYumeto/nilakantha), eight hundred years later, with the words that differ and the English of both books. 31 of them have other words |
| [notes.tsv](notes.tsv) | 471 notes, each with the words on which it hangs |
| [glossary.tsv](glossary.tsv) | 133 words |
| [readings.tsv](readings.tsv) | 40 places where we follow something else than the print of 1976, with the reason |
| [additions-of-the-editor.tsv](additions-of-the-editor.tsv) | the 47 additions of the editor of 1976 that are left out or replaced, with the reason |
| [small-misprints.tsv](small-misprints.tsv) | 13 small misprints put right |
| [figures/figures.py](figures/figures.py) | the 58 drawings, calculated from the numbers in the text |
| [calculation/](calculation/) | the 80 pairs of grinders and quotients in the 91 verses at the end of the chapter on mathematics, checked by program |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20261231/](translation-20261231/) | how the text and the English were made: instructions, the first translation, what the readers found, every change |

To translate the book into another language, start from `commentary.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, and `backmatter.tex`.

## What the calculation showed

- All 80 pairs in the 91 verses are right. One of them, the Moon in thirds, is not the smallest that works.
- About a dozen numbers are wrong in the print; `readings.tsv` has them with the calculation. In the first pair of the grinding for the Sun, for example, 51,011 has to be 59,011, and so it stands correctly later on.
- The 58 drawings could all be made from the numbers in the text; `figures.py` says where the edition has something else.

## Where the Sanskrit comes from

*Āryabhaṭīya of Āryabhaṭa, with the Commentary of Bhāskara I and Someśvara*, critically edited by Kripa Shankar Shukla, New Delhi, Indian National Science Academy, 1976. The edition rests on five manuscripts for Bhāskara, four in Trivandrum and one in London, and on one in Bombay for Someśvara. We typed it anew. In the footnotes of the edition there are about 370 places where all manuscripts agree against the print. Nearly always the editor was right to change them. At six places the manuscripts are right, and our text follows them ([readings.tsv](readings.tsv)). He completed the text in square brackets at more than 900 places. 47 of these additions, 234 words, are explanations of his own or sentences that say more than the text demands; they are left out or replaced, and [additions-of-the-editor.tsv](additions-of-the-editor.tsv) lists them with the reason. A long gap in the explanation of the eclipses (under verse 42 of the last chapter) is filled with eight sentences of another old commentator, Sūryadeva Yajvan, from K. V. Sarma's edition of 1976. A digital text with separated words by Danielle Feller (2001, [Göttingen Register of Electronic Texts in Indian Languages](https://gretil.sub.uni-goettingen.de/)) was used only to find typing mistakes. The introduction, the headings, the footnotes, and the drawings of the editor are not reproduced.

## Glossary

The technical words of this translation are collected in a glossary, which anyone may use for other translations: [glossary.tsv](glossary.tsv).

All our glossaries together: [look up a word](https://kokunoyumeto.github.io/mathematical-glossaries/) · [all lists with Sanskrit words](https://github.com/KokunoYumeto/mathematical-glossaries/blob/main/languages/sanskrit.md) · [the whole collection](https://github.com/KokunoYumeto/mathematical-glossaries).

## Rights

The old text is in the public domain ([why](RIGHTS_OF_THE_COMMENTARY.md)). Where we hold rights, in the AI-produced translation, notes, glossary, drawings, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](LICENSE). The outlines of the Devanagari letters in `reader/sa-glyphs.tex` come from the font Shobhika and stay under the SIL Open Font License 1.1 (its text stands in that file).

Sanskrit typed by Claude Opus 5.6 and Claude Sonnet 5.6 (Anthropic, both effort low). English translation: OpenAI GPT-6.2 Sol (reasoning effort max), a part of it read again by GPT-6.3 Astra (reasoning effort max). The three readings: Claude Opus 5.6 (effort high). Decisions, notes, glossary, drawings, typesetting: Claude Opus 5.6 (effort max).
