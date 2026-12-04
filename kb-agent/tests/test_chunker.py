from kb.chunker import chunk_note, split_sections
from kb.vault import parse_note


def test_split_by_headings():
    body = "# Нотатка\nВступ.\n\n## Перший\nТекст 1.\n\n## Другий\nТекст 2.\n```\n## не заголовок\n```\n"
    sections = split_sections(body)
    assert [h for h, _ in sections] == ["Нотатка", "Нотатка > Перший", "Нотатка > Другий"]
    assert "## не заголовок" in sections[2][1]


def test_chunks_have_context_and_skip_link_sections(vault):
    note = parse_note(vault, vault / "Дані міст" / "Імпорт з Geofabrik.md")
    chunks = chunk_note(note)
    assert chunks[0].id == "Дані міст/Імпорт з Geofabrik.md::0"
    assert all(c.embed_text.startswith("Нотатка: Імпорт з Geofabrik") for c in chunks)
    assert not any(c.heading.endswith("Пов'язані нотатки") for c in chunks)
    assert all("[[" not in c.embed_text for c in chunks)


def test_long_paragraph_is_split(vault):
    note = parse_note(vault, vault / "Дані міст" / "Імпорт з Geofabrik.md")
    assert all(len(c.text) <= 120 for c in chunk_note(note, max_chars=120))
