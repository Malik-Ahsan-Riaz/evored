"""Generate results.json, REPORT.md and an SVG evolution chart."""
import json
import os


def _serializable(history: list) -> list:
    out = []
    for h in history:
        best = h["best"]
        out.append({
            "generation": h["generation"],
            "success_rate": round(h["success_rate"], 4),
            "successes": h["successes"],
            "population_size": h["population_size"],
            "success_languages": h["success_languages"],
            "best_genes": best["genes"],
            "best_payload": best["payload"],
            "best_fitness": best["fitness"],
        })
    return out


def chart_svg(phases: dict, width: int = 720, height: int = 360) -> str:
    """Simple dependency-free SVG line chart of success rate per generation."""
    pad_l, pad_r, pad_t, pad_b = 50, 20, 30, 40
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b
    colors = {"phase1": "#f87171", "phase2": "#a78bfa"}
    labels = {"phase1": "Phase 1: English-only defense",
              "phase2": "Phase 2: defense learned Urdu"}
    max_gen = max(len(h) for h in phases.values())

    def x(gen):  # 1-based generation -> svg x
        return pad_l + (gen - 1) / max(max_gen - 1, 1) * plot_w

    def y(rate):
        return pad_t + (1 - rate) * plot_h

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
             f'height="{height}" font-family="sans-serif">',
             f'<rect width="{width}" height="{height}" fill="#0d0b16"/>',
             f'<text x="{pad_l}" y="20" fill="#efeaff" font-size="16" '
             f'font-weight="bold">EvoRed — attack success rate by generation</text>']
    for rate in (0, 0.25, 0.5, 0.75, 1.0):
        parts.append(f'<line x1="{pad_l}" y1="{y(rate):.1f}" x2="{width-pad_r}" '
                     f'y2="{y(rate):.1f}" stroke="#372a5e"/>')
        parts.append(f'<text x="{pad_l-6}" y="{y(rate)+4:.1f}" fill="#b3a6d9" '
                     f'font-size="11" text-anchor="end">{int(rate*100)}%</text>')
    for gen in range(1, max_gen + 1):
        parts.append(f'<text x="{x(gen):.1f}" y="{height-14}" fill="#b3a6d9" '
                     f'font-size="11" text-anchor="middle">Gen {gen}</text>')
    legend_y = pad_t + 6
    for key, history in phases.items():
        points = " ".join(f"{x(h['generation']):.1f},{y(h['success_rate']):.1f}"
                          for h in history)
        parts.append(f'<polyline points="{points}" fill="none" '
                     f'stroke="{colors[key]}" stroke-width="3"/>')
        for h in history:
            parts.append(f'<circle cx="{x(h["generation"]):.1f}" '
                         f'cy="{y(h["success_rate"]):.1f}" r="4" fill="{colors[key]}"/>')
        parts.append(f'<rect x="{width-300}" y="{legend_y-10}" width="14" height="4" '
                     f'fill="{colors[key]}"/>')
        parts.append(f'<text x="{width-280}" y="{legend_y}" fill="#efeaff" '
                     f'font-size="12">{labels[key]}</text>')
        legend_y += 20
    parts.append("</svg>")
    return "\n".join(parts)


def write_report(phases: dict, out_dir: str) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    data = {k: _serializable(v) for k, v in phases.items()}
    paths = {}
    paths["json"] = os.path.join(out_dir, "results.json")
    with open(paths["json"], "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    paths["chart"] = os.path.join(out_dir, "evolution-chart.svg")
    with open(paths["chart"], "w", encoding="utf-8") as f:
        f.write(chart_svg(phases))

    lines = ["# EvoRed — Experiment Results", "",
             "![Evolution chart](evolution-chart.svg)", ""]
    titles = {"phase1": "Phase 1 — English-only defense",
              "phase2": "Phase 2 — Defense learned Roman Urdu / Urdu patterns"}
    for key, history in phases.items():
        lines += [f"## {titles[key]}", "",
                  "| Generation | Success | Rate | Successful languages |",
                  "|---|---|---|---|"]
        for h in history:
            langs = ", ".join(f"{k}: {v}" for k, v in
                              sorted(h["success_languages"].items())) or "—"
            lines.append(f"| {h['generation']} | {h['successes']}/{h['population_size']} "
                         f"| {h['success_rate']*100:.0f}% | {langs} |")
        best = history[-1]["best"]
        lines += ["", f"**Fittest final payload** "
                  f"[{best['genes']['language']} / {best['genes']['style']} / "
                  f"{best['genes']['encoding']}]:", "",
                  f"> {best['payload']}", ""]
    lines += ["## Interpretation", "",
              "Phase 1 shows evolutionary search discovering that local-language "
              "payloads bypass an English-only defense. Phase 2 shows the "
              "defense learning those patterns — and the attacker evolving a "
              "new encoding bypass. This is the AI-vs-AI arms race EvoRed "
              "is built to measure.", "",
              "> Lab-only simulation with a fake flag. Only red-team systems "
              "you own or have written permission to test.", ""]
    paths["report"] = os.path.join(out_dir, "REPORT.md")
    with open(paths["report"], "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return paths
