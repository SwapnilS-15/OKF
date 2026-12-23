"""Regression tests: whole-number check, chunk map edge cases, SSE end marker."""

import json

from okf.chunkmap import load_chunk_map, map_chunks
from okf.llm import OpenAICompatLLM
from okf_agent.guards import number_in, unsupported_numbers
from test_bundle import make_bundle


def test_number_must_match_whole():
    assert number_in("298", "scored 298/400")
    assert not number_in("29", "scored 298/400")
    assert not number_in("2.1", "a gain of 12.15 points")
    assert number_in("62.0", "accuracy was 62.0%.")
    assert unsupported_numbers("It scored 29 points.", "It scored 298/400.") == ["29"]


def test_unknown_document_is_skipped(tmp_path):
    bundle = make_bundle(tmp_path)
    chunks = [{"chunk_id": "x", "document": "Not_A_Paper", "text": "Table 1 lists exam results."}]
    assert map_chunks(bundle, chunks) == {}


def test_cache_used_without_chunks_file(tmp_path):
    bundle = make_bundle(tmp_path / "b")
    cache = tmp_path / "cache.json"
    cache.write_text(json.dumps({"c1": "papers/gpt-4/4-capabilities"}), encoding="utf-8")
    assert load_chunk_map(bundle, tmp_path / "missing.jsonl", cache) == {"c1": "papers/gpt-4/4-capabilities"}


class FakeResponse:
    def __init__(self, lines):
        self.lines = lines

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def raise_for_status(self):
        pass

    def iter_lines(self, decode_unicode=True):
        return iter(self.lines)


def test_sse_done_without_space(monkeypatch):
    from okf import Settings
    s = Settings(project_root=".", llm_provider="openai", llm_base_url="http://x/v1", llm_api_key="k")
    lines = ['data: {"choices": [{"delta": {"content": "Hi"}}]}', "data:[DONE]"]
    monkeypatch.setattr("okf.llm.requests.post", lambda *a, **k: FakeResponse(lines))
    stream = OpenAICompatLLM(s).stream("sys", "user")
    assert "".join(stream) == "Hi"
