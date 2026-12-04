import pytest

from kb.vault import iter_notes, parse_note, resolve_note_path

from .conftest import NOTES_IN_FIXTURE


def test_properties_and_links(vault):
    note = parse_note(vault, vault / "Дані міст" / "Столиця країни завжди місто.md")
    assert note.tags == ["дані-міст", "osm", "виняток"]
    assert note.aliases == ["BR-001 виняток"]
    assert "Типи місць OpenStreetMap" in note.links
    assert "source" in note.properties and "updated" in note.properties


def test_templates_and_service_dirs_are_skipped(vault):
    paths = [n.path for n in iter_notes(vault)]
    assert len(paths) == NOTES_IN_FIXTURE
    assert not any(p.startswith(("_templates", ".obsidian")) for p in paths)


def test_resolve_by_title_and_path(vault):
    assert resolve_note_path(vault, "Дати візитів").name == "Дати візитів.md"
    assert resolve_note_path(vault, "Оцінювання/Шкала оцінок міста").is_file()


def test_path_outside_vault_is_rejected(vault):
    with pytest.raises(ValueError):
        resolve_note_path(vault, "../../etc/passwd")
