import contextlib
import os

import httpx
import pytest
import respx

from biogripper.scout import sources as S

OPENALEX = {"results": [{"title": "Cat tongue papillae wick saliva", "doi": "https://doi.org/10.1073/PNAS.1",
                         "publication_year": 2018, "abstract_inverted_index": {"Cats": [0], "groom": [1]},
                         "open_access": {"is_oa": True, "oa_url": "https://www.pnas.org/doi/pdf/10.1073/pnas.1"},
                         "best_oa_location": {"pdf_url": "https://www.pnas.org/doi/pdf/10.1073/pnas.1"},
                         "primary_location": {"source": {"display_name": "PNAS"}},
                         "authorships": [{"author": {"display_name": "A. Noel"}}], "cited_by_count": 40}]}
S2 = {"data": [{"title": "Bee grooming combs", "year": 2021, "abstract": "Combs.", "venue": "JEB",
                "externalIds": {"DOI": "10.1242/jeb.2", "ArXiv": "2101.00001"},
                "openAccessPdf": {"url": "https://arxiv.org/pdf/2101.00001"}, "authors": [{"name": "B"}],
                "citationCount": 3}]}
CROSSREF = {"message": {"items": [{"DOI": "10.1016/J.X.3", "title": ["Snail radula scraping"],
                                   "issued": {"date-parts": [[2019, 5]]}, "abstract": "<jats:p>Radula &amp; teeth.</jats:p>",
                                   "container-title": ["Acta"], "author": [{"given": "C", "family": "D"}]}]}}
ARXIV = ('<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">'
         '<entry><id>http://arxiv.org/abs/2303.09861v2</id><title>SpiRobs:\n logarithmic spirals</title>'
         '<published>2023-03-17T00:00:00Z</published><summary>Spiral robots.</summary>'
         '<author><name>Z. Wang</name></author><arxiv:doi>10.1016/j.device.2025.1</arxiv:doi></entry></feed>')


@respx.mock
def test_four_searches_return_hits():
    respx.get("https://api.openalex.org/works").mock(return_value=httpx.Response(200, json=OPENALEX))
    respx.get("https://api.semanticscholar.org/graph/v1/paper/search").mock(return_value=httpx.Response(200, json=S2))
    respx.get("https://api.crossref.org/works").mock(return_value=httpx.Response(200, json=CROSSREF))
    respx.get("https://export.arxiv.org/api/query").mock(return_value=httpx.Response(200, text=ARXIV))
    oa = S.search_openalex("cat tongue")[0]
    assert (oa.doi, oa.year, oa.abstract, oa.oa_url) == ("10.1073/pnas.1", 2018, "Cats groom",
                                                         "https://www.pnas.org/doi/pdf/10.1073/pnas.1")
    s2 = S.search_s2("bee comb")[0]
    assert (s2.doi, s2.arxiv, s2.oa_url) == ("10.1242/jeb.2", "2101.00001", "https://arxiv.org/pdf/2101.00001")
    cr = S.search_crossref("radula")[0]
    assert (cr.doi, cr.year, cr.abstract) == ("10.1016/j.x.3", 2019, "Radula & teeth.")
    ax = S.search_arxiv("spiral robot")[0]
    assert (ax.arxiv, ax.title, ax.year, ax.doi) == ("2303.09861", "SpiRobs: logarithmic spirals", 2023,
                                                     "10.1016/j.device.2025.1")


@respx.mock
def test_keys_and_mailto_are_used_when_present(monkeypatch):
    monkeypatch.setenv("OPENALEX_API_KEY", "k1")
    monkeypatch.setenv("OPENALEX_MAILTO", "lab@example.org")
    monkeypatch.setenv("S2_API_KEY", "k2")
    oa = respx.get("https://api.openalex.org/works").mock(return_value=httpx.Response(200, json={"results": []}))
    s2 = respx.get("https://api.semanticscholar.org/graph/v1/paper/search").mock(
        return_value=httpx.Response(200, json={"data": []}))
    S.search_openalex("q")
    S.search_s2("q")
    q = oa.calls[0].request.url.params
    assert q["api_key"] == "k1" and q["mailto"] == "lab@example.org"
    assert s2.calls[0].request.headers["x-api-key"] == "k2"


@respx.mock
def test_without_keys_no_key_is_sent():
    oa = respx.get("https://api.openalex.org/works").mock(return_value=httpx.Response(200, json={"results": []}))
    S.search_openalex("q")
    assert "api_key" not in oa.calls[0].request.url.params and "mailto" not in oa.calls[0].request.url.params


@respx.mock
@pytest.mark.parametrize("source", S.SOURCES)
def test_429_returns_empty_with_warning(source):
    respx.route().mock(return_value=httpx.Response(429, headers={"Retry-After": "1"}))
    with pytest.warns(UserWarning, match="429"):
        assert S.search(source, "anything") == []


@respx.mock
def test_network_error_returns_empty_and_is_not_cached():
    route = respx.get("https://api.crossref.org/works").mock(side_effect=httpx.ConnectError("down"))
    with pytest.warns(UserWarning):
        assert S.search_crossref("q") == []
    route.mock(return_value=httpx.Response(200, json=CROSSREF))
    assert len(S.search_crossref("q")) == 1


@respx.mock
def test_search_is_cached():
    route = respx.get("https://api.crossref.org/works").mock(return_value=httpx.Response(200, json=CROSSREF))
    S.search_crossref("Radula")
    S.search_crossref("radula ")
    assert route.call_count == 1


@respx.mock
def test_fetch_text_open_access_only():
    respx.get("https://arxiv.org/html/2303.09861").mock(return_value=httpx.Response(
        200, text="<html><script>x()</script><p>" + "Spiral arm. " * 300 + "</p></html>",
        headers={"content-type": "text/html"}))
    t = S.fetch_text("arXiv:2303.09861v2", max_chars=50)
    assert t.startswith("Spiral arm.") and len(t) == 50 and "x()" not in t
    with pytest.raises(S.FetchError, match="open-access"):
        S.fetch_text("https://www.sciencedirect.com/science/article/pii/S1")
    respx.get("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC123/fullTextXML").mock(
        return_value=httpx.Response(200, text="<article><body><p>Tendon lock.</p></body></article>",
                                    headers={"content-type": "application/xml"}))
    assert "Tendon lock." in S.fetch_text("https://pmc.ncbi.nlm.nih.gov/articles/PMC123/")


@respx.mock
def test_fetch_text_allows_oa_url_seen_in_a_search():
    respx.get("https://api.openalex.org/works").mock(return_value=httpx.Response(200, json=OPENALEX))
    S.search_openalex("cat tongue")
    respx.get("https://www.pnas.org/doi/pdf/10.1073/pnas.1").mock(return_value=httpx.Response(
        200, text="<p>Papillae are hollow.</p>", headers={"content-type": "text/html"}))
    assert "Papillae are hollow." in S.fetch_text("https://www.pnas.org/doi/pdf/10.1073/pnas.1")


def test_get_skips_any_exception_per_url(monkeypatch):
    """A malformed URL (batch 3: IDNA `UnicodeError` on an Unpaywall URL) warns and returns None."""
    def boom(url, **kw):
        if "bad" in url:
            raise UnicodeError("encoding with 'idna' codec failed (UnicodeError: label empty or too long)")
        raise RuntimeError("anything else")

    monkeypatch.setattr(S.httpx, "get", boom)
    with pytest.warns(UserWarning, match="UnicodeError"):
        assert S._get("unpaywall", "https://bad..example.org/x.pdf") is None
    with pytest.warns(UserWarning, match="RuntimeError"):
        assert S._get("web", "https://example.org/x.pdf") is None


def test_get_real_malformed_url_does_not_raise():
    with pytest.warns(UserWarning):
        assert S._get("web", "https://" + "a" * 70 + "..example.org/x") is None


@respx.mock
def test_doi_text_skips_a_bad_oa_url(monkeypatch):
    """One bad Unpaywall location is skipped; the next one is read (the g011 crash in batch 3)."""
    monkeypatch.setenv("OPENALEX_MAILTO", "lab@example.org")
    respx.get(url__startswith="https://api.openalex.org/works/doi:").mock(return_value=httpx.Response(404))
    respx.get("https://api.unpaywall.org/v2/10.1/x").mock(return_value=httpx.Response(200, json={
        "oa_locations": [{"url": "https://bad.example.org/a"}, {"url": "https://ok.example.org/b"}]}))
    respx.get("https://bad.example.org/a").mock(side_effect=UnicodeError("label empty or too long"))
    respx.get("https://ok.example.org/b").mock(return_value=httpx.Response(
        200, text="<p>" + "Readable text. " * 400 + "</p>", headers={"content-type": "text/html"}))
    with pytest.warns(UserWarning):
        assert "Readable text." in S._doi_text("10.1/x")


def test_throttle_resets_a_corrupted_stamp(monkeypatch):
    monkeypatch.setenv("BIOGRIPPER_SCOUT_RATE_SCALE", "0.01")
    stamp = S.cache_root() / ".rate" / "arxiv"
    stamp.parent.mkdir(parents=True, exist_ok=True)
    stamp.write_text("1760990000.1231760990003.456")  # two concatenated stamps (batch 3)
    with pytest.warns(UserWarning, match="corrupted rate stamp"):
        S._throttle("arxiv")
    float(stamp.read_text())  # one clean stamp again
    S._throttle("arxiv")
    float(stamp.read_text())


def test_throttle_stamp_is_on_disk_before_unlock(monkeypatch):
    """Another handle reads the new stamp while the lock is still held."""
    monkeypatch.setenv("BIOGRIPPER_SCOUT_RATE_SCALE", "0.001")
    seen = []
    real = S._locked

    @contextlib.contextmanager
    def spy(path):
        with real(path) as f:
            yield f
            seen.append(path.read_text())  # runs before real()'s flush and unlock
    monkeypatch.setattr(S, "_locked", spy)
    S._throttle("crossref")
    assert seen and float(seen[0]) > 0


def test_norm_ids():
    assert S.norm_doi("https://doi.org/10.1126/SciRobotics.abf9710") == "10.1126/scirobotics.abf9710"
    assert S.norm_arxiv("https://arxiv.org/abs/2303.09861v3") == "2303.09861"


net = pytest.mark.skipif(os.environ.get("BIOGRIPPER_NET") != "1", reason="network tests need BIOGRIPPER_NET=1")


@net
def test_live_openalex_and_arxiv(monkeypatch, tmp_path):
    monkeypatch.setenv("BIOGRIPPER_SCOUT_RATE_SCALE", "1")
    assert S.search_openalex("fin ray effect gripper", 3)
    assert S.search_arxiv("logarithmic spiral soft robot", 3)
