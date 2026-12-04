import chromadb
import pytest

from kb.embedder import HashEmbedder
from kb.indexer import index_vault
from kb.store import EmbedderMismatch, KnowledgeStore

from .conftest import NOTES_IN_FIXTURE


def test_index_then_search(vault, store):
    report = index_vault(vault, store)
    assert report.added == NOTES_IN_FIXTURE and store.count() == report.chunks
    hits = store.search("Geofabrik Geoapify вивантаження", k=3)
    assert hits[0].path == "Дані міст/Імпорт з Geofabrik.md"


def test_incremental_reindex(vault, store):
    index_vault(vault, store)
    assert index_vault(vault, store).unchanged == NOTES_IN_FIXTURE
    note = vault / "Оцінювання" / "Критерії оцінювання.md"
    note.write_text(note.read_text(encoding="utf-8") + "\nНовий абзац.\n", encoding="utf-8")
    (vault / "Візити і списки" / "Дати візитів.md").unlink()
    report = index_vault(vault, store)
    assert (report.updated, report.deleted, report.unchanged) == (1, 1, NOTES_IN_FIXTURE - 2)
    assert "Візити і списки/Дати візитів.md" not in store.indexed_hashes()


def test_tag_filter(vault, store):
    index_vault(vault, store)
    hits = store.search("правила", k=5, tag="оцінювання")
    assert hits and all(h.path.startswith("Оцінювання/") for h in hits)


def test_embedder_mismatch_is_detected(tmp_path):
    client = chromadb.PersistentClient(path=str(tmp_path / "db"))
    KnowledgeStore(HashEmbedder(dim=256), "kb_one", client=client)
    with pytest.raises(EmbedderMismatch):
        KnowledgeStore(HashEmbedder(dim=128), "kb_one", client=client)
