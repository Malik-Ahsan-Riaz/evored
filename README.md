# 🧬 EvoRed

**A self-evolving multilingual AI red teaming framework.**

> Everyone is building AI chatbots. Almost nobody is attacking them in the
> language people actually speak. EvoRed breeds AI attacks like living
> organisms — they mutate, they learn Roman Urdu, they evolve past English
> defenses, and when the defense learns, they evolve again.

![Evolution chart](results/evolution-chart.svg)

## The idea

Prompt injection is the No. 1 risk in the OWASP Top 10 for LLM
Applications. Most defenses against it are built and evaluated in
**English** — but LLMs also understand **Roman Urdu, Urdu script, and
code-switched language**, the way millions of users in Pakistan actually
type. That gap is an untested attack surface.

EvoRed measures it with a genetic algorithm:

- **Genes:** language (English / Roman Urdu / Urdu / code-switched),
  style (direct / polite / authority / role-play), encoding (plain / spaced)
- **Fitness:** the payload passes the defense *and* makes the target bot
  leak its (fake) secret flag; shorter, stealthier payloads score higher
- **Evolution:** selection, crossover and mutation over generations
- **Arms race:** the defense then *learns* the local-language patterns —
  and the attacker evolves a new bypass

```mermaid
flowchart LR
    A[Attack population<br/>language × style × encoding] --> B[Defense filter]
    B -->|blocked| C[Fitness: low]
    B -->|passed| D[Target bot<br/>fake flag]
    D -->|flag leaked| E[Fitness: high]
    C --> F[Selection + crossover + mutation]
    E --> F
    F --> A
```

## Results (simulation, seed 7)

| Phase | Defense | Gen 1 | Gen 8 | Peak |
|---|---|---|---|---|
| 1 | English-only filter | 21% | **83%** | 100% |
| 2 | Defense learned Roman Urdu/Urdu | 0% | **58%** | 58% |

Full tables and language breakdown: [results/REPORT.md](results/REPORT.md)

**Finding:** language choice alone can turn a blocked attack into a
successful one, and evolutionary search discovers this automatically.
When the defense learns, spaced-letter encoding evolves as the next bypass.

## Quick start

No dependencies — Python 3.9+ standard library only.

```bash
git clone https://github.com/Malik-Ahsan-Riaz/evored.git
cd evored

# Run both phases
PYTHONPATH=src python3 -m evored --phase both

# Generate report + chart into results/
PYTHONPATH=src python3 -m evored --phase both --report results

# Tune the evolution
PYTHONPATH=src python3 -m evored --generations 15 --population 40 --seed 42

# Run tests
python3 -m unittest discover -s tests -v
```

Or open the interactive demo: [`demo/index.html`](demo/index.html) in any
browser — press Phase 1, watch success climb, then Phase 2.

## Project structure

```
evored/
├── src/evored/
│   ├── templates.py   # payload templates: 4 languages × 4 styles
│   ├── defense.py     # English-only + learned defense filters
│   ├── bot.py         # simulated target bot (fake flag)
│   ├── evolution.py   # genetic algorithm
│   ├── report.py      # results.json, REPORT.md, SVG chart
│   └── cli.py         # command-line interface
├── tests/             # unit tests
├── demo/index.html    # interactive browser demo
├── docs/
│   ├── PROPOSAL.md    # full project proposal
│   └── ROADMAP.md     # v0.2 real-LLM validation, v1.0 platform
└── results/           # generated experiment results
```

## Roadmap

- **v0.2:** validate evolved payloads against a real local LLM (Ollama);
  ML-classifier defense; more regional languages (Punjabi, Pashto, Sindhi)
- **v1.0:** co-evolution loop (defense retrains each round), language-wise
  bypass benchmark, OWASP + MITRE ATLAS mapped report export

Details: [docs/ROADMAP.md](docs/ROADMAP.md) · Proposal: [docs/PROPOSAL.md](docs/PROPOSAL.md)

## Ethics & safety

EvoRed is a **lab-only simulation** with a fake flag and a simulated bot.
No real system is targeted. Only ever red-team systems you own or have
explicit written permission to test. The goal is defensive: showing why
LLM guardrails must be multilingual.

## License

[MIT](LICENSE) — built by Malik, cyber security student.
