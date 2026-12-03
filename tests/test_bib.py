import bib_tools
from _common import normalize_doi, normalize_title

BIB = r"""
@article{keller1993,
  author = {Keller, Kevin Lane},
  title = {Conceptualizing, Measuring, and Managing Customer-Based Brand Equity},
  journal = {Journal of Marketing}, year = {1993}, volume = {57}, number = {1},
  doi = {10.1177/002224299305700101}
}
@article{keller1993dup,
  author = "Keller, K. L.",
  title = "Conceptualizing, measuring and managing customer-based brand equity",
  journal = "J. Marketing", year = 1993,
  doi = {https://doi.org/10.1177/002224299305700101}
}
@article{kellerNoDoi,
  author = {Keller, Kevin L.},
  title = {Conceptualizing, measuring, and managing customer based brand equity},
  year = {1993}
}
@article{keller2003,
  author = {Keller, Kevin Lane},
  title = {Conceptualizing, Measuring, and Managing Customer-Based Brand Equity},
  year = {2003}
}
"""


def test_parse():
    e = bib_tools.parse_bibtex(BIB)
    assert [x["key"] for x in e] == ["keller1993", "keller1993dup", "kellerNoDoi", "keller2003"]
    assert e[1]["year"] == "1993"
    assert e[0]["volume"] == "57"


def test_dedupe_doi_and_probable_title_but_not_different_year():
    dups = bib_tools.find_duplicates(bib_tools.parse_bibtex(BIB))
    pairs = {(a, b) for a, b, _ in dups}
    assert ("keller1993", "keller1993dup") in pairs
    assert ("keller1993", "kellerNoDoi") in pairs
    assert not any("keller2003" in p for p in pairs)


def test_normalizers():
    assert normalize_doi("https://doi.org/10.1177/ABC") == "10.1177/abc"
    assert normalize_doi("doi: 10.1000/x1") == "10.1000/x1"
    assert normalize_doi("not a doi") == ""
    assert normalize_title("<i>Brand</i> Équity: a Test!") == "brand equity a test"
