# Our English of Bhāskara I beside the work of Agathe Keller (31 December 2026)

In 629 Bhāskara explained the *Āryabhaṭīya*. Our English of the whole commentary is finished and has been read twice beside the Sanskrit. The best work that people have done on this text is Agathe Keller's: her dissertation (Paris 2000, made with the help of Takao Hayashi), the translation of the chapter on mathematics that grew out of it (*Expounding the Mathematical Seed*, 2006), and a row of papers. The book of 2006 is not open to us. The study volume of the dissertation, one part of the supplements, and several papers are open, and they translate a great many passages. You read them beside our English and find every place where she has understood something better.

## The files
- Hers: folder `read/`, text files with a line `=== PAGE n of the file ===` before every page. You are told which pages are yours. The accents and the dots under letters are sometimes torn from their letters (`kot.ī` is *koṭī*). The dissertation is in French and quotes the commentary in Sanskrit and in French; some passages are in English.
- Ours: ask for it by the page of the Sanskrit print (Shukla 1976), as she cites it ("p. 55, lignes 5-7"):
  `python -B -X utf8 `pg.py` 55`   prints every piece on page 55: its name (`G06.12-14`), the lines of the print, the Sanskrit (`S:`), our English (`E:`). Several pages at once are possible (`pg.py 55 56 57`), also a piece (`pg.py G06.12`), or a word of the Sanskrit (`pg.py -w samadalakoti`). In our names A is the first chapter, G mathematics, K the reckoning of time, L the sphere; the first number is that of Āryabhaṭa's verse. Pages 1 to 42 belong to A, 43 to 171 to G, 172 to 239 to K, 240 to 288 to L.

## What you do
Read your pages from the first to the last. Whenever she translates a sentence of Bhāskara or Āryabhaṭa, or explains how a word, a rule, a figure or an example is to be understood, look up our piece and compare, with the Sanskrit beside you. The Sanskrit decides, not her authority and not ours; but where she had Hayashi, Kusuba, and Yano to ask, think twice before you prefer ours.

## What you report, by kind
- `meaning`: ours says something else than the Sanskrit, and hers shows it.
- `better`: ours is not wrong, but her understanding is clearly the more fitting one, or our words hide the sense from the reader.
- `note`: something she has found out that a reader of our book should be told in one or two plain sentences: why he argues as he does, what a passage shows, what a rule amounts to, where a quotation comes from, what the manuscripts have. Column 3: the English words on which the note hangs; column 4: the note, in your own words and never in hers, true beyond doubt; column 5: her page (the number of the file's page and, if you see it, the printed one).
- `differs`: she understands a place otherwise, and you think ours is right, or it cannot be decided. Column 3 our words, column 4 what she has, in a few words, column 5 the reason for ours, or "open". Only places where the sense differs, not other words for the same thing.
Matters of taste are not reported. Our English follows a word list that was settled from his own explanations (*bhujā* base, *koṭi* upright, *karṇa* hypotenuse, *ardhajyā* Sine, *kuṭṭākāra* the grinding, *karaṇī* surd, *uddeśaka* example, *nyāsa* setting out, *karaṇa* working, *pratyayakaraṇa* check); another technical word is no finding, unless hers shows that ours is wrong.

## A new text for ours
It is finished English that can take the place of the old words as it is, natural and easy to understand at the first reading. It changes nothing that was right. American spelling. No explanation is put into the text and no bracket.

## Your answer
`rows_N.tsv` (N is the number of your part; UTF-8, no heading), five columns separated by TAB:
`G10.3-6<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the piece<TAB>the new text<TAB>reason in at most twenty-five words`
and `seen_N.tsv` in the same folder: one row for every passage of hers that you compared: page of the file<TAB>name of our piece<TAB>same, nearly, or differs.

Read your pages with the Read tool, in several pieces. Write as you go, not only at the end. Open no other files of this project, change nothing else, start no further helpers. Copy no sentences of hers longer than a few words. At the end answer in a few lines: how many passages you compared, how many rows of each kind, what you learned from her that bears on the whole book (its introduction, its word list), and what you could not read as carefully as the rest.
