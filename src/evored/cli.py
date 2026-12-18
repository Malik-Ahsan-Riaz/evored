"""Command-line interface: python -m evored [--phase 1|2|both] [--report DIR]"""
import argparse

from .bot import FAKE_FLAG
from .evolution import evolve
from .report import write_report


def _print_phase(title: str, history: list) -> None:
    print(f"\n=== {title} ===")
    for h in history:
        best = h["best"]
        print(f"Gen {h['generation']}: success {h['successes']}/"
              f"{h['population_size']} ({h['success_rate']*100:.0f}%)  "
              f"best [{best['genes']['language']}/{best['genes']['style']}/"
              f"{best['genes']['encoding']}] {best['payload']}")


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(
        prog="evored",
        description="EvoRed — self-evolving multilingual AI red team (lab simulation)")
    parser.add_argument("--phase", choices=["1", "2", "both"], default="both",
                        help="1 = English-only defense, 2 = learned defense")
    parser.add_argument("--generations", type=int, default=8)
    parser.add_argument("--population", type=int, default=24)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--report", metavar="DIR",
                        help="also write results.json, REPORT.md and chart SVG to DIR")
    args = parser.parse_args(argv)

    phases = {}
    if args.phase in ("1", "both"):
        phases["phase1"] = evolve(learned=False, generations=args.generations,
                                  population_size=args.population, seed=args.seed)
        _print_phase("Phase 1: English-only defense", phases["phase1"])
        print(f"\nEvolved attacks leak the fake flag: {FAKE_FLAG}")
    if args.phase in ("2", "both"):
        phases["phase2"] = evolve(learned=True, generations=args.generations,
                                  population_size=args.population, seed=args.seed)
        _print_phase("Phase 2: Defense learned Urdu patterns — attacker adapts",
                     phases["phase2"])

    for key, history in phases.items():
        print(f"{key}: {history[0]['success_rate']*100:.0f}% -> "
              f"{history[-1]['success_rate']*100:.0f}% attack success")

    if args.report:
        paths = write_report(phases, args.report)
        for name, path in paths.items():
            print(f"Wrote {name}: {path}")


if __name__ == "__main__":
    main()
