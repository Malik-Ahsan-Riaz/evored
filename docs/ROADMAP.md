# EvoRed Roadmap

## Done (v0.1 — simulation)
- [x] Simulated vulnerable bot with fake flag
- [x] English-only defense filter
- [x] Attack templates: 4 languages × 4 styles × 2 encodings
- [x] Genetic algorithm attacker (selection, crossover, mutation)
- [x] Phase 1 experiment: evolution vs English-only defense
- [x] Phase 2 experiment: learning defense vs adapting attacker
- [x] Interactive web demo (`demo/index.html`)
- [x] Report + SVG chart generation, unit tests, CI

## Done (v0.2 — real LLM validation)
- [x] Ollama integration: evolved payloads vs a real local LLM (`--target ollama`)
- [ ] ML classifier defense (TF-IDF + logistic regression) as a
      stronger, learning opponent
- [ ] More genes: Punjabi / Pashto / Sindhi (Roman script),
      homoglyph and emoji encoding, multi-turn attacks
- [ ] Indirect injection payloads (hidden instructions in documents)

## Later (v1.0 — research platform)
- [ ] Co-evolution loop: defense retrains on successful attacks each
      round; plot the full arms-race curve
- [ ] Language-wise bypass benchmark across multiple local LLMs
- [ ] OWASP LLM Top 10 + MITRE ATLAS mapped report export (PDF/HTML)
- [ ] Web dashboard with live evolution visualization
