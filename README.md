# Topology

A course in metric spaces and general topology, at the level of the last
undergraduate year or the first graduate year, written to be read
alongside three textbooks:

- **Ó Searcóid**, *Metric Spaces* — the concrete notion of distance taken as
  far as it will go before anything more abstract is introduced;
- **López**, *Point-Set Topology: A Working Textbook* — topological spaces,
  homeomorphisms, products and quotients, with many worked exercises;
- **McCluskey & McMaster**, *Undergraduate Topology: A Working Textbook* —
  nets, filters and the separation axioms, which the other two do not
  treat.

The repository holds three kinds of documents.

- **The book** (`book/`) explains each topic once, in the order that seemed
  clearest. Each chapter ends with a box giving the matching sections of
  the three textbooks, and with exercises; the solutions are in a separate
  volume.
- **The reading guides** (`guides/`), one per textbook. A guide does not
  explain the theory again. For each chapter of its textbook it says where
  the material is in the book, what the author does differently, what to
  watch for in the text, and it solves the textbook's exercises. The guide
  to Ó Searcóid covers all his chapters; the guide to López covers his Chapters 2–10.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.

It is one book of a series written on the same conventions; the others
cite its results instead of proving them again (see *Related* below).

**Status: drafted.** All chapters and the appendix are written, with
exercises and full solutions. The status column below says, for each
chapter, whether it is *drafted* (written, not yet checked) or *reviewed*
(checked by the author).

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/topology/releases/download/latest/Topology.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/topology/releases/download/latest/Topology_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/topology/releases/download/latest/Topology_Essentials.pdf) (revision volume)
- [reading guide to Ó Searcóid](https://github.com/CL-BZH/topology/releases/download/latest/Guide_OSearcoid.pdf)
- [reading guide to López](https://github.com/CL-BZH/topology/releases/download/latest/Guide_Lopez.pdf)

## Contents and concordance

Where each chapter is in the three textbooks: sections of Ó Searcóid and
López, and chapters (with section titles) of McCluskey & McMaster, whose
sections are not numbered. A dash means that the textbook does not treat
the topic.

| | Chapter | Status | Ó Searcóid | López | McCluskey & McMaster |
|---|---|---|---|---|---|
| | **Part I — Metric Spaces** | | | | |
| 1 | Metric Spaces | drafted | 1 | 4.1 | 1 (Metric spaces) |
| 2 | Distance to a Set | drafted | 2 | 3.3 (Def. 3.3.9), 4.4 (Def. 4.4.6) | — |
| 3 | Interior, Closure and Boundary | drafted | 3, 4.2 | 3.3, 4.3 | 2 (Def. 2.10, Prop. 2.11) |
| 4 | Open and Closed Sets | drafted | 4.1, 4.3–4.5, 4.7, 5 | 4.1–4.3 | 1 (Def. 1.12) |
| 5 | Convergence and Cauchy Sequences | drafted | 6 | 4.4 | 3 (Convergent sequences) |
| 6 | Bounded and Totally Bounded Sets | drafted | 7.1–7.10 | 4.1 (Def. 4.1.3) | — |
| 7 | Continuity | drafted | 8 | 5.1–5.3 | 1 (Def. 1.13), 3 (Def. 3.1, Lemma 3.2) |
| 8 | Uniform Continuity and Lipschitz Maps | drafted | 9.1–9.8 | — | — |
| 9 | Completeness | drafted | 4.6–4.7, 6.11, 10.1–10.9, 10.12 | — | — |
| 10 | Contractions and Baire's Theorem | drafted | 9.9, 10.10–10.11 | — | — |
| 11 | Compactness in Metric Spaces | drafted | 12.1–12.7, 12.10–12.11 | 9.2 | 4 (Sequential compactness) |
| 12 | Equivalent Metrics and Norms | drafted | 13 | — | — |
| | **Part II — General Topology** | | | | |
| 13 | Topological Spaces | drafted | 4.3–4.4 | 2.1, 2.3, 2.5, 3.3 | 2 |
| 14 | Bases, Neighbourhoods and Countability | drafted | — | 2.2, 2.4, 3.1–3.2 | 4 (Separability), 5 (Base, Complete separability) |
| 15 | Sequences, Nets and Filters | drafted | — | 3.4 | 3 (Convergent sequences, Nets, Filters) |
| 16 | Continuous Maps and Homeomorphisms | drafted | 8.4 | 5, 6 | 3 (Continuity) |
| 17 | Product Spaces | drafted | 4.5 | 7 | 5 (Product spaces, Product theorems, Infinite products) |
| 18 | Quotient Spaces | drafted | — | 10 | — |
| 19 | Connectedness | drafted | 11 | 8 | 4 (Connectedness) |
| 20 | Compactness | drafted | 12.2–12.5 (cover arguments) | 9.1–9.2 | 3 (3.43), 4 (4.11–4.25), 5 (5.28, 5.35–5.36), 6 (6.6–6.9) |
| 21 | Separation Axioms | drafted | 10.9 (Tietze, for metric spaces) | 6 (Exercise 6.8: T0–T2) | 6 (6.1–6.30) |
| 22 | Spaces of Continuous Functions | drafted | 7.4, 7.7, 8.9, 10.8, 12.8–12.9 | — | — |
| | **Appendix** | | | | |
| A | Sets, Countability and Zorn's Lemma | drafted | Appendices A–B | — | 1 (Sets and mappings, Zorn's lemma 1.4) |

López's last chapter, on the fundamental group, belongs to algebraic
topology and is not covered.

## Repository layout

```
book/
  main.tex            the book
  solutions.tex       the solutions volume (reads numbers from main.aux)
  essentials.tex      the Essentials volume (reads numbers from main.aux)
  chapters.tex        one \include per chapter
  chapters/           one file per chapter
  solutions/          one file of solutions per chapter
  essentials/         one file of Essentials per chapter
  frontmatter/        preface
  figures/            TikZ fragments generated by tools/
guides/
  osearcoid/          reading guide to Ó Searcóid
  lopez/              reading guide to López
tex/                  packages and visual style shared by all documents
tools/                the plan of the book (make_placeholders.py) and
                      scripts that compute the data of some figures
references/           the textbooks and other sources (no PDFs)
STYLE.md              environments, notation and writing conventions
```

## Building

A TeX Live installation with `latexmk` is enough. The solutions volume,
the Essentials and the guides read chapter and result numbers from `book/main.aux`, so the
book is built first (the Makefiles do it).

```sh
cd book
make                                       # the book -> main.pdf
make chapter CH=chapters/01-metric-spaces  # one chapter -> chapter.pdf
make solutions                             # the book, then solutions.pdf
make essentials                            # the book, then essentials.pdf
cd ../guides/osearcoid                     # or ../guides/lopez
make                                       # the book, then the guide
```

## Conventions

Every result that is stated is proved; a definition only defines; after
definitions and proofs, a box says in words what they mean; computations
are written first as an expression, then with numbers; figures stand on
their own. Exercise statements of the textbooks are restated in our own
words and referred to by number. See [`STYLE.md`](STYLE.md).

## Related

Books of the same series:

- [Measure Theory](https://github.com/CL-BZH/measure-theory)
- [Advanced Calculus for Machine Learning](https://github.com/CL-BZH/advanced-calculus-for-ml)
- [Distribution Theory](https://github.com/CL-BZH/distribution-theory)

## License

MIT; see [`LICENSE`](LICENSE).
