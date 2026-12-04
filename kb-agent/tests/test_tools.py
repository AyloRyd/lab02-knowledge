from kb.tools import KnowledgeTools


def test_search_returns_fragments_with_sources(tools):
    result = tools.search_knowledge("шкала оцінок від 1 до 10")
    assert result.startswith("<fragment")
    assert 'source="[[Шкала оцінок міста#' in result


def test_threshold_gives_not_found(tools):
    strict = KnowledgeTools(tools.store, tools.vault, max_distance=0.01)
    assert strict.search_knowledge("рецепт борщу").startswith("NOT_FOUND")


def test_read_note_and_errors(tools):
    assert 'path="Візити і списки/Дати візитів.md"' in tools.read_note("Дати візитів")
    assert tools.read_note("Неіснуюча").startswith("NOT_FOUND")
    assert tools.read_note("../../.ssh/id_rsa").startswith("ERROR")


def test_template_is_not_readable(tools):
    assert tools.read_note("Нотатка").startswith("NOT_FOUND")
