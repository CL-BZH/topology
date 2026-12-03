"""Write the placeholder files of the chapters that are not drafted yet.

Each placeholder has the chapter title, its label, a subtitle, the planned
contents and the matching sections of the three books (O Searcoid, Lopez,
McCluskey & McMaster), and an empty solutions file for the solutions
volume.  A file is only written if it does not exist, so drafted chapters
and their solutions are never overwritten.
Run from the repository root:  python3 tools/make_placeholders.py
"""
import textwrap
from pathlib import Path

# (number, slug, title, subtitle, planned contents,
#  O Searcoid, Lopez, McCluskey & McMaster)
# The number 0 marks an appendix: its file is named A-<slug>.tex.
CHAPTERS = [
    # ----------------------------------------------------------- Part I
    (1, "metric-spaces", "Metric Spaces",
     "Distance, made into axioms",
     ["the axioms of a metric, and why each one is there",
      "examples: $\\R^n$ with the $p$-metrics, the discrete metric, "
      "sequence and function spaces, the Hamming and edit distances",
      "metrics from norms on vector spaces",
      "subspaces, isometries, metrics on products",
      "pseudometrics and the quotient that makes them metrics"],
     "1", "4.1", "1 (Metric spaces)"),
    (2, "distance", "Distance to a Set",
     "Diameter, distance from a point to a set, nearest points",
     ["the diameter of a set",
      "the distance $\\dist(x, A)$ from a point to a set; it is "
      "1-Lipschitz in $x$",
      "isolated points and accumulation points described with "
      "$\\dist$",
      "the distance between two sets",
      "nearest points: existence questions, left open until "
      "compactness"],
     "2", "3.3 (Def.~3.3.9), 4.4 (Def.~4.4.6)", "---"),
    (3, "closure-interior", "Interior, Closure and Boundary",
     "Points that are close to a set, and points that are inside it",
     ["boundary points: $\\dist(x, A) = 0$ and $\\dist(x, A^c) = 0$",
      "closure and interior, and how they relate to the boundary",
      "behaviour under unions, intersections and complements",
      "closure and interior in a subspace",
      "dense sets"],
     "3, 4.2", "3.3, 4.3", "2 (Def.~2.10, Prop.~2.11)"),
    (4, "open-closed", "Open and Closed Sets",
     "The sets that contain none, or all, of their boundary",
     ["open and closed sets; open and closed balls",
      "the open sets of a metric space form a topology",
      "open sets of subspaces and of products",
      "nests of closed sets",
      "balls in normed spaces: convexity and what fails in general "
      "metric spaces"],
     "4.1, 4.3--4.5, 4.7, 5", "4.1--4.3", "1 (Def.~1.12)"),
    (5, "convergence", "Convergence and Cauchy Sequences",
     "Limits, subsequences, and sequences that ought to converge",
     ["convergent sequences; uniqueness of limits",
      "limits superior and inferior of real sequences",
      "closure and interior described by sequences",
      "subsequences and cluster points",
      "Cauchy sequences; convergence in subspaces and products"],
     "6", "4.4", "3 (Convergent sequences)"),
    (6, "boundedness", "Bounded and Totally Bounded Sets",
     "Sets that fit in one ball, and sets that fit in finitely many "
     "small ones",
     ["bounded sets; the space $\\Bnd(X)$ of bounded functions and the "
      "supremum metric",
      "uniform versus pointwise convergence",
      "the Hausdorff metric between sets",
      "totally bounded sets; their behaviour in subspaces and "
      "products"],
     "7.1--7.10", "---", "---"),
    (7, "continuity", "Continuity",
     "Maps that send nearby points to nearby points",
     ["continuity at a point: the $\\eps$--$\\delta$, ball and "
      "sequence forms",
      "limits of functions",
      "global continuity: preimages of open and of closed sets",
      "open and closed maps; compositions, restrictions, gluing on "
      "unions",
      "maps into products; the space $\\Cont(X)$ of continuous "
      "functions"],
     "8", "5.3", "3 (Continuity)"),
    (8, "uniform-continuity", "Uniform Continuity and Lipschitz Maps",
     "One $\\delta$ for every point",
     ["uniformly continuous maps; what they preserve that continuous "
      "maps do not",
      "Lipschitz maps; differentiable maps with bounded derivative",
      "compositions, unions and products",
      "contractions"],
     "9.1--9.8", "---", "---"),
    (9, "completeness", "Completeness",
     "Spaces in which every Cauchy sequence converges",
     ["complete spaces and complete subsets; closed subsets of complete "
      "spaces",
      "products of complete spaces; completeness of $\\R^n$, of "
      "$\\Bnd(X)$ and of bounded continuous functions",
      "completeness of the Hausdorff metric",
      "extending uniformly continuous maps",
      "the completion of a metric space",
      "Cantor's intersection theorem in complete spaces; complete spaces "
      "are those closed in every superspace"],
     "4.6--4.7, 10.1--10.9, 10.12", "---", "---"),
    (10, "fixed-points-baire", "Contractions and Baire's Theorem",
     "Two theorems that only complete spaces allow",
     ["Banach's fixed-point theorem, with the error estimates",
      "applications: Newton's method, integral equations, the Bellman "
      "operator of reinforcement learning",
      "Baire's category theorem",
      "applications: continuous nowhere-differentiable functions, "
      "uniform boundedness (preview of functional analysis)"],
     "9.9, 10.10--10.11", "---", "---"),
    (11, "metric-compactness", "Compactness in Metric Spaces",
     "Every sequence has a convergent subsequence",
     ["compactness by open covers; sequential compactness",
      "compact $=$ complete and totally bounded",
      "the Heine--Borel theorem in $\\R^n$",
      "continuous maps on compact spaces: extreme values, uniform "
      "continuity, the Lebesgue number",
      "nearest points revisited; local compactness",
      "all norms on a finite-dimensional space are equivalent"],
     "12.1--12.7, 12.10--12.11", "9.2", "4 (Sequential compactness)"),
    (12, "equivalent-metrics", "Equivalent Metrics and Norms",
     "When two distances describe the same space",
     ["topologically, uniformly and Lipschitz equivalent metrics",
      "which properties each kind of equivalence preserves",
      "equivalent norms",
      "homeomorphic, uniformly homeomorphic and bi-Lipschitz "
      "equivalent spaces"],
     "13", "---", "---"),
    # ---------------------------------------------------------- Part II
    (13, "topological-spaces", "Topological Spaces",
     "Open sets without a distance",
     ["the axioms of a topology; examples: metric, discrete, "
      "indiscrete, cofinite, Sierpi\\'nski",
      "closed sets, closure, interior and boundary in a topological "
      "space",
      "comparing topologies: finer and coarser",
      "subspace topology",
      "metrizable and non-metrizable spaces"],
     "4.3--4.4", "2.1, 2.3, 2.5, 3.3", "2"),
    (14, "bases-neighbourhoods", "Bases, Neighbourhoods and Countability",
     "Describing a topology by a few of its open sets",
     ["bases and subbases; the topology they generate",
      "neighbourhoods and neighbourhood bases",
      "first and second countability, separability",
      "the Sorgenfrey line"],
     "---", "2.2, 2.4, 3.1--3.2", "4 (Separability), 5 (Base, "
     "Complete separability)"),
    (15, "convergence-nets", "Sequences, Nets and Filters",
     "Convergence in a general topological space",
     ["convergent sequences in a topological space; limits need not "
      "be unique",
      "where sequences are not enough: closure in spaces that are not "
      "first countable",
      "nets, subnets and their limits",
      "filters (briefly) and their relation to nets"],
     "---", "3.4", "3 (Convergent sequences, Nets, Filters)"),
    (16, "continuous-maps", "Continuous Maps and Homeomorphisms",
     "Maps that respect the open sets",
     ["continuous maps between topological spaces; equivalent forms",
      "homeomorphisms and topological invariants",
      "constructing homeomorphisms between subsets of Euclidean "
      "spaces",
      "embeddings; open and closed maps",
      "initial topologies"],
     "8.4", "5, 6", "3 (Continuity)"),
    (17, "products", "Product Spaces",
     "The coarsest topology that makes the projections continuous",
     ["finite products; the product topology and its basis",
      "continuity into a product",
      "infinite products: product versus box topology",
      "products of metric spaces"],
     "4.5", "7", "5 (Product spaces, Product theorems, Infinite "
     "products)"),
    (18, "quotients", "Quotient Spaces",
     "Gluing points together",
     ["the quotient topology; final topologies",
      "identifications: circle, torus, M\\\"obius band, projective "
      "plane",
      "constructing homeomorphisms from quotients",
      "maps between quotient spaces"],
     "---", "10", "---"),
    (19, "connectedness", "Connectedness",
     "Spaces that cannot be split into two open pieces",
     ["connected spaces; the connected subsets of $\\R$",
      "continuous images, unions, closures and products",
      "connected components; totally disconnected spaces",
      "path-connected and polygonally connected spaces",
      "the intermediate value theorem as a corollary"],
     "11", "8", "4 (Connectedness)"),
    (20, "compactness", "Compactness",
     "Finite subcovers, in any topological space",
     ["compact spaces and subsets; the finite intersection property",
      "compact subsets of Hausdorff spaces are closed; continuous "
      "bijections from compact to Hausdorff spaces",
      "Tychonoff's theorem (with Zorn's lemma)",
      "local compactness; the one-point compactification",
      "where the metric chapter's results hold in general and where "
      "they fail"],
     "12 (cover arguments)", "9.1", "4 (Compactness, Local "
     "compactness), 5"),
    (21, "separation", "Separation Axioms",
     "Separating points and closed sets by open sets",
     ["$T_1$, Hausdorff, regular, completely regular and normal spaces",
      "metric spaces are normal; compact Hausdorff spaces are normal",
      "Urysohn's lemma",
      "the Tietze extension theorem",
      "Urysohn's metrization theorem"],
     "10.9 (Tietze, for metric spaces)", "---", "6"),
    (22, "function-spaces", "Spaces of Continuous Functions",
     "Compactness and density in $C(K)$",
     ["$\\Cont(K)$ with the supremum norm is a Banach space",
      "equicontinuity and the Arzel\\`a--Ascoli theorem",
      "the Stone--Weierstrass theorem",
      "application: universal approximation by neural networks",
      "paths of minimum length"],
     "7.4, 7.7, 8.9, 10.8, 12.8--12.9", "---", "---"),
    # --------------------------------------------------------- appendix
    (0, "sets", "Sets, Countability and Zorn's Lemma",
     "The set theory the book uses",
     ["sets, maps, images and preimages; how preimages commute with "
      "unions, intersections and complements",
      "countable and uncountable sets",
      "the axiom of choice and Zorn's lemma"],
     "Appendices A--B", "---", "1 (Sets and mappings, Zorn's lemma)"),
]

TEMPLATE = r"""% {kind} {num}: {title} -- not written yet
\chapter{{{title}}}
\label{{ch:{slug}}}
\chaptersubtitle{{{subtitle}}}

\begin{{chapterplan}}
\begin{{itemize}}
{items}
\end{{itemize}}
\end{{chapterplan}}

\begin{{sources}}
\begin{{tabular}}{{@{{}}ll@{{}}}}
\'O Searc\'oid & {os} \\
L\'opez & {lopez} \\
McCluskey \& McMaster & {mcm}
\end{{tabular}}
\end{{sources}}
"""

SOLUTIONS = """% Solutions to the exercises of {kind} {num}: {title}
% (none yet: the chapter is not written)
"""


def file_stem(num: int, slug: str) -> str:
    return f"A-{slug}" if num == 0 else f"{num:02d}-{slug}"


def main() -> None:
    book = Path(__file__).resolve().parent.parent / "book"
    for num, slug, title, subtitle, items, os_, lopez, mcm in CHAPTERS:
        stem = file_stem(num, slug)
        kind, label = ("Appendix", "A") if num == 0 else ("Chapter", num)
        path = book / "chapters" / f"{stem}.tex"
        if not path.exists():
            body = "\n".join(
                textwrap.fill(f"\\item {it}", width=78, initial_indent="  ",
                              subsequent_indent="        ",
                              break_on_hyphens=False,
                              break_long_words=False)
                for it in items)
            path.write_text(TEMPLATE.format(
                kind=kind, num=label, slug=slug, title=title,
                subtitle=subtitle, items=body, os=os_, lopez=lopez,
                mcm=mcm))
            print("wrote", path.relative_to(book))
        sol = book / "solutions" / f"{stem}.tex"
        if not sol.exists():
            sol.write_text(SOLUTIONS.format(kind=kind, num=label,
                                            title=title))
            print("wrote", sol.relative_to(book))


if __name__ == "__main__":
    main()
