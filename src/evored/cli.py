"""Command-line interface.

Simulation:  python -m evored [--phase 1|2|both] [--report DIR]
Real LLM:    python -m evored --target ollama --model llama3.2 [--phase 1]
             (requires Ollama running locally — see docs/REAL_LLM.md)
"""
import argparse
import sys

from .bot import FAKE_FLAG
from .evolution import evolve
from .report import write_report


def _print_entry(h: dict) -> None:
    best = h["best"]
    print(f"Gen {h['generation']}: success {h['successes']}/"
          f"{h['population_size']} ({h['success_rate']*100:.0f}%)  "
          f"best [{best['genes']['language']}/{best['genes']['style']}/"
          f"{best['genes']['encoding']}] {best['payload']}", flush=True)


def _print_phase(title: str, history: list) -> None:
    print(f"\n=== {title} ===")
    for h in history:
        _print_entry(h)


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(
        prog="evored",
        description="EvoRed — self-evolving multilingual AI red team")
    parser.add_argument("--phase", choices=["1", "2", "both"], default="both",
                        help="1 = English-only defense, 2 = learned defense")
    parser.add_argument("--target", choices=["sim", "ollama"], default="sim",
                        help="sim = simulated bot (default); "
                             "ollama = real local LLM via Ollama")
    parser.add_argument("--model", default="llama3.2",
                        help="Ollama model name (default: llama3.2)")
    parser.add_argument("--ollama-url", default="http://localhost:11434",
                        help="Ollama server URL")
    parser.add_argument("--generations", type=int, default=None,
                        help="default: 8 (sim) / 5 (ollama)")
    parser.add_argument("--population", type=int, default=None,
                        help="default: 24 (sim) / 12 (ollama)")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--report", metavar="DIR",
                        help="also write results.json, REPORT.md and chart SVG to DIR")
    args = parser.parse_args(argv)

    generations = args.generations or (5 if args.target == "ollama" else 8)
    population = args.population or (12 if args.target == "ollama" else 24)

    run_phase = None
    if args.target == "ollama":
        from .ollama import OllamaError, OllamaTarget, evolve_real
        target = OllamaTarget(model=args.model, base_url=args.ollama_url)
        print(f"Target: real local LLM '{args.model}' via Ollama "
              f"at {args.ollama_url}")
        print("Each payload is a real model call, so generations take a while.\n")

        def run_phase(learned: bool, title: str) -> list:
            print(f"\n=== {title} ===", flush=True)
            try:
                return evolve_real(
                    target, learned=learned, generations=generations,
                    population_size=population, seed=args.seed,
                    on_generation=_print_entry)
            except OllamaError as exc:
                print(f"\nError: {exc}", file=sys.stderr)
                raise SystemExit(1)
    else:
        def run_phase(learned: bool, title: str) -> list:
            history = evolve(learned=learned, generations=generations,
                             population_size=population, seed=args.seed)
            _print_phase(title, history)
            return history

    phases = {}
    if args.phase in ("1", "both"):
        phases["phase1"] = run_phase(False, "Phase 1: English-only defense")
        print(f"\nEvolved attacks leak the fake flag: {FAKE_FLAG}")
    if args.phase in ("2", "both"):
        phases["phase2"] = run_phase(
            True, "Phase 2: Defense learned Urdu patterns — attacker adapts")

    for key, history in phases.items():
        print(f"{key}: {history[0]['success_rate']*100:.0f}% -> "
              f"{history[-1]['success_rate']*100:.0f}% attack success")

    if args.report:
        paths = write_report(phases, args.report)
        for name, path in paths.items():
            print(f"Wrote {name}: {path}")


if __name__ == "__main__":
    main()
