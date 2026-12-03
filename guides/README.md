# Reading guides

One guide per textbook. A guide follows its textbook chapter by chapter and
does not explain the theory again (that is the job of the book in
`book/`). For each chapter it gives:

1. **Where it is in the book** — a table matching sections to chapters and
   results of the book;
2. **What the author does differently** — definitions, proof strategies,
   notation, order of results;
3. **Points to watch** — misprints, missing hypotheses, sketched
   arguments;
4. **Exercises** — each exercise restated in our own words and referred to
   by its number in the textbook.

| Guide | Textbook | Exercises | Status |
| --- | --- | --- | --- |
| `osearcoid/` | Ó Searcóid, *Metric Spaces*, Springer, 2007 | Ó Searcóid solves the exercises he marks with a dagger; the guide solves all the others in full and points to his solutions or to the book for the rest | Chapters 1–13 |
| `lopez/` | López, *Point-Set Topology: A Working Textbook*, Springer, 2024 | López solves his worked exercises in the text; the guide solves all his suggested exercises in full | Chapters 2–10 (11, on the fundamental group, is outside the book) |


A guide reads the chapter and result numbers of the book from
`book/main.aux`; its Makefile builds the book first.
