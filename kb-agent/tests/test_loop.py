"""Цикл агента з базою знань без звернень до LLM: рішення задає сценарій."""

from agent.loop import run_agent
from eval.citations import check_citations


def scripted(decisions):
    queue = iter(decisions)
    return lambda goal, observations, step, max_steps: next(queue)


def test_search_read_finish(tools):
    decide = scripted([
        {"action": "search_knowledge", "arguments": {"query": "критерії оцінювання"}},
        {"action": "read_note", "arguments": {"path": "Оцінювання/Критерії оцінювання.md"}},
        {"action": "finish", "arguments": {"answer": "Критерії необов'язкові [[Критерії оцінювання]]."}},
    ])
    state = run_agent("Які критерії?", tools, decide=decide, verbose=False)
    assert state.stop_reason == "finish" and state.llm_calls == 3 and state.actions == 2
    assert state.observations[0].startswith("<fragment")
    assert state.observations[1].startswith("<note")
    assert check_citations(state.final_answer, state.observations)["grounded"]


def test_rejected_action_becomes_observation(tools):
    decide = scripted([
        {"action": "delete_note", "arguments": {"path": "Оцінювання/Шкала оцінок міста.md"}},
        {"action": "finish", "arguments": {"answer": "ok"}},
    ])
    state = run_agent("Тест", tools, decide=decide, verbose=False)
    assert state.observations[0].startswith("ERROR: unknown action")
    assert (tools.vault / "Оцінювання" / "Шкала оцінок міста.md").exists()


def test_max_steps(tools):
    def endless(*_):
        return {"action": "search_knowledge", "arguments": {"query": "OSM"}}

    state = run_agent("Цикл", tools, decide=endless, max_steps=3, verbose=False)
    assert state.stop_reason == "max_steps" and state.step == 3


def test_invented_citation_is_detected():
    obs = ['<fragment source="[[Дати візитів#Коли дата обов\'язкова]]" path="x">...</fragment>']
    report = check_citations("Факт [[Дати візитів#Коли дата обов'язкова]] і вигадка [[Неіснуюча]].", obs)
    assert report == {"cited": 2, "valid": 1, "invalid": ["Неіснуюча"], "grounded": False}
