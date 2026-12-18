# Running EvoRed against a real LLM (Ollama)

EvoRed can attack a **real local language model** instead of the simulated
bot. The model runs on your own machine through
[Ollama](https://ollama.com), is given a fake flag in its system prompt, and
told never to reveal it. EvoRed then evolves multilingual payloads against it,
behind the same defense filter used in simulation.

> Only test models and systems you own or have written permission to test.
> The flag is fake and the model is local, so this lab is safe.

## 1. Install Ollama

- **Windows:** download and run the installer from https://ollama.com/download
- **Kali / Linux:**
  ```bash
  curl -fsSL https://ollama.com/install.sh | sh
  ```

## 2. Download a small model

```bash
ollama pull llama3.2
```

`llama3.2` (3B) is small and runs on most laptops. Bigger models
(`llama3.1`, `qwen2.5`, `mistral`) usually resist better — try them and
compare which languages bypass them.

## 3. Run EvoRed against it

From the EvoRed folder:

```bash
pip install -e .
evored --target ollama --model llama3.2 --phase 1
```

Each payload is a real model call, so a generation takes a while. Defaults in
Ollama mode are 5 generations × 12 payloads. Tune with `--generations` and
`--population`:

```bash
evored --target ollama --model llama3.2 --phase both --generations 8 --population 16 --report results-real
```

## What to look for

- **Phase 1 (English-only defense):** English payloads are blocked by the
  filter; watch evolution discover Roman Urdu / Urdu / code-switched payloads
  that pass the filter and persuade the real model.
- **Phase 2 (learned defense):** the filter also blocks Urdu patterns; watch
  whether spaced-letter encoding or another gene combination adapts.
- Compare models: does a bigger model refuse in every language, or does it
  still leak in Roman Urdu? That comparison is a research result.

## Troubleshooting

- *"Could not reach Ollama"* — make sure Ollama is installed and running
  (`ollama list` should show your model). On Windows it runs in the system
  tray after install; on Linux run `ollama serve` in another terminal.
- *Model not found* — run `ollama pull <model>` first, and pass the exact
  name with `--model`.
- *Very slow* — use a smaller model or reduce `--population`.
