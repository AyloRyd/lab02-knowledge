# lab02-knowledge

Лабораторна робота № 2 з дисципліни «Штучний інтелект у програмній інженерії» (ХНУРЕ, ПЗПІ-23-2, Малишкін А. С.).

База знань до кваліфікаційної роботи Flanr: сховище Obsidian `kb-vault` (окремий ZIP у релізі), індекс Chroma і агент з ЛР 1 з діями `search_knowledge` і `read_note`.

- `kb-agent/kb/` — читання сховища, фрагменти, ембединги, Chroma, інкрементна індексація, дії агента;
- `kb-agent/agent/` — цикл агента з ЛР 1 з новим простором дій;
- `kb-agent/eval/` — контрольний набір, hit@k/MRR, перевірка посилань;
- `kb-agent/experiment/` — 5 запитів × (one-shot, RAG, агент);
- `report/` — звіт; `KB-CARD.md` — паспорт бази знань.

Запуск: задати `.env` за `.env.example`, потім `uv run python -m kb.indexer` і `uv run python main.py "питання"` (`--mode rag|oneshot`).
