import argparse
import json
import time
from pathlib import Path

from agent.loop import MAX_STEPS, run_agent
from baseline import one_shot_answer, rag_answer
from eval.citations import check_citations
from kb.tools import build_tools


def save(kind: str, payload: dict) -> Path:
    Path("traces").mkdir(exist_ok=True)
    path = Path("traces") / f"{kind}_{time.strftime('%Y%m%d_%H%M%S')}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="Агент з базою знань Obsidian + Chroma")
    parser.add_argument("goal", help="питання до бази знань у лапках")
    parser.add_argument("--mode", choices=["agent", "rag", "oneshot"], default="agent")
    parser.add_argument("--max-steps", type=int, default=MAX_STEPS)
    args = parser.parse_args()

    started = time.perf_counter()
    if args.mode == "oneshot":
        print(one_shot_answer(args.goal))
        print(f"\n[one-shot] LLM calls: 1, time: {time.perf_counter() - started:.2f} s")
        return

    tools = build_tools()
    if args.mode == "rag":
        answer, prompt = rag_answer(args.goal, tools)
        seconds = time.perf_counter() - started
        citations = check_citations(answer, [prompt])
        print(answer)
        print(f"\n[rag] LLM calls: 1, embedding calls: {tools.store.embedder.calls}, "
              f"time: {seconds:.2f} s")
        print(f"citations: {json.dumps(citations, ensure_ascii=False)}")
        print(f"saved: {save('rag', {'goal': args.goal, 'answer': answer, 'prompt': prompt, 'citations': citations})}")
        return

    state = run_agent(args.goal, tools, max_steps=args.max_steps)
    embed_calls = tools.store.embedder.calls
    print("\nFINAL ANSWER:\n" + (state.final_answer or ""))
    print(f"\n[agent] steps: {state.step}, LLM calls: {state.llm_calls}, actions: {state.actions}, "
          f"embedding calls: {embed_calls}, stop: {state.stop_reason}, "
          f"time: {time.perf_counter() - started:.2f} s")
    payload = {"goal": state.goal, "stop_reason": state.stop_reason, "steps": state.step,
               "llm_calls": state.llm_calls, "actions": state.actions,
               "embedding_calls": embed_calls, "final_answer": state.final_answer,
               "trace": state.trace}
    print(f"trace saved: {save('trace', payload)}")


if __name__ == "__main__":
    main()
