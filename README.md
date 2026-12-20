# 🧬 EvoRed

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Tests](https://img.shields.io/badge/Tests-11%20passing-brightgreen) ![AI Security](https://img.shields.io/badge/AI%20Security-Red%20Team-red)

![EvoRed evolution chart](results_chart.png)


**A self-evolving multilingual AI red teaming framework.**

> Everyone is building AI chatbots. Almost nobody is attacking them in the
> language people actually speak. EvoRed breeds AI attacks like living
> organisms — they mutate, they learn Roman Urdu, they evolve past English
> defenses, and when the defense learns, they evolve again.

## Screenshots

![EvoRed running in terminal](docs/terminal.png)

Phase 1 mein attack success 21% se 83% tak gaya, aur jab defense ne Urdu seekh liya to bhi evolution ne 0% se 58% tak ka rasta nikaal liya.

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
git clone https://github.com/MalikAhsanRiaz/evored.git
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

## Real LLM mode (Ollama)

EvoRed can also attack a **real local language model**. Install
[Ollama](https://ollama.com), pull a small model, and point EvoRed at it —
the model holds the fake flag and is told never to reveal it:

```bash
ollama pull llama3.2
pip install -e .
evored --target ollama --model llama3.2 --phase 1
```

Full guide (Windows + Kali, troubleshooting): [docs/REAL_LLM.md](docs/REAL_LLM.md)

## Project structure

```
evored/
├── src/evored/
│   ├── templates.py   # payload templates: 4 languages × 4 styles
│   ├── defense.py     # English-only + learned defense filters
│   ├── bot.py         # simulated target bot (fake flag)
│   ├── ollama.py      # real local LLM target via Ollama
│   ├── evolution.py   # genetic algorithm
│   ├── report.py      # results.json, REPORT.md, SVG chart
│   └── cli.py         # command-line interface
├── tests/             # unit tests
├── demo/index.html    # interactive browser demo
├── docs/
│   ├── PROPOSAL.md    # full project proposal
│   ├── REAL_LLM.md    # Ollama mode guide (Windows + Kali)
│   ├── ROADMAP.md     # what's done, what's next
│   └── terminal.png   # screenshot above
└── results/           # generated experiment results
```

## Roadmap

- **v0.2:** ✅ real local LLM validation via Ollama (`--target ollama`);
  next: ML-classifier defense; more regional languages (Punjabi, Pashto, Sindhi)
- **v1.0:** co-evolution loop (defense retrains each round), language-wise
  bypass benchmark, OWASP + MITRE ATLAS mapped report export

Details: [docs/ROADMAP.md](docs/ROADMAP.md) · Proposal: [docs/PROPOSAL.md](docs/PROPOSAL.md)

## Ethics & safety

EvoRed is a **lab-only** tool with a fake flag. Simulation mode targets a
simulated bot; Ollama mode targets a model running on your own machine.
No third-party system is targeted. Only ever red-team systems you own or have
explicit written permission to test. The goal is defensive: showing why
LLM guardrails must be multilingual.

## Installation

Sirf Python 3.9 ya us se naya chahiye. Simulation mode ke liye koi extra
library nahi lagti. Ollama sirf real-LLM mode ke liye hai.

### Windows

1. [python.org](https://www.python.org/downloads/) se Python install karo.
   Setup ke pehle screen par **"Add Python to PATH"** par tick lazmi lagana,
   warna `python` command nahi chalegi.
2. Is page par green **Code** button dabao, phir **Download ZIP**.
   ZIP ko extract kar lo.
3. Extract kiye hue folder ko kholo, oopar address bar par click karo,
   `cmd` likho aur Enter dabao. Black window usi folder mein khul jayegi.
4. Pehle check kar lo Python chal raha hai:

   ```bat
   python --version
   ```

5. Phir tool install karke chalao:

   ```bat
   pip install -e .
   evored --phase both
   ```

   Agar `evored` command na chale to ye wala tareeqa use karo:

   ```bat
   set PYTHONPATH=src
   python -m evored --phase both
   ```

### Kali / Linux

1. Terminal kholo aur project clone karo:

   ```bash
   git clone https://github.com/MalikAhsanRiaz/evored.git
   cd evored
   ```

2. Python check karo: `python3 --version`
3. Install karke chalao:

   ```bash
   pip install -e . --break-system-packages
   evored --phase both
   ```

   Install nahi karna to seedha aise bhi chal jata hai:

   ```bash
   PYTHONPATH=src python3 -m evored --phase both
   ```

### Usage examples

```bash
# dono phases chalao
evored --phase both

# sirf phase 1, zyada generations ke saath
evored --phase 1 --generations 15 --population 40 --seed 42

# report aur chart results/ folder mein banao
evored --phase both --report results

# tests chalao
python3 -m unittest discover -s tests -v
```

Browser wala demo dekhna ho to `demo/index.html` double-click karke khol lo.

### Real-LLM mode (optional)

[Ollama](https://ollama.com/download) install karo, phir:

```bash
ollama pull llama3.2
evored --target ollama --model llama3.2 --phase 1
```

Poori guide: [docs/REAL_LLM.md](docs/REAL_LLM.md)

## License

[MIT](LICENSE) — built by Malik, cyber security student.
