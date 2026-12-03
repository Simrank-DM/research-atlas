"""Adversarial citation tests: fabricated references, mismatched DOIs, retractions, lookup failures.
All network calls are mocked; the real lookup is exercised manually (see docs/troubleshooting.md)."""
import verify_doi

KELLER = {"title": ["Conceptualizing, Measuring, and Managing Customer-Based Brand Equity"],
          "issued": {"date-parts": [[1993, 1]]}, "container-title": ["Journal of Marketing"]}


def fetch_ok(doi):
    return KELLER


def test_real_reference_verifies():
    r = verify_doi.verify("10.1177/002224299305700101", "Conceptualizing, measuring, and managing customer-based brand equity", fetch_ok)
    assert r["result"] == "metadata_verified"


def test_fabricated_title_on_real_doi_is_caught():
    r = verify_doi.verify("10.1177/002224299305700101", "Personalization algorithms and Gen Z loyalty in luxury fashion", fetch_ok)
    assert r["result"] == "title_mismatch" and r["register_status"] == "conflicting"


def test_fabricated_doi_not_found():
    r = verify_doi.verify("10.9999/made.up.2024.001", "Anything", lambda d: None)
    assert r["result"] == "not_found"


def test_lookup_failure_never_verifies():
    def boom(doi):
        raise verify_doi.LookupError_("timeout")
    r = verify_doi.verify("10.1177/002224299305700101", "Conceptualizing", boom)
    assert r["result"] == "pending" and r["register_status"] == "pending"


def test_retraction_detected_even_if_title_matches():
    msg = dict(KELLER, **{"updated-by": [{"type": "retraction", "DOI": "10.1177/retraction"}]})
    r = verify_doi.verify("10.1177/002224299305700101", KELLER["title"][0], lambda d: msg)
    assert r["result"] == "retracted"
    msg2 = dict(KELLER, relation={"is-retracted-by": [{"id": "10.1/x"}]})
    assert verify_doi.verify("10.1234/abc", KELLER["title"][0], lambda d: msg2)["result"] == "retracted"


def test_invalid_doi_and_missing_title():
    assert verify_doi.verify("not-a-doi", "x", fetch_ok)["result"] == "invalid_doi"
    assert verify_doi.verify("10.1177/002224299305700101", None, fetch_ok)["result"] == "pending"
