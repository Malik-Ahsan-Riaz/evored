# Project Proposal

## Title
**EvoRed: A Self-Evolving Multilingual AI Red Teaming Framework for
Detecting Language-Based Bypasses in LLM Defenses**

**Student:** Malik
**Domain:** Cyber Security — Red Teaming / AI Security

---

## 1. Problem Statement
Large Language Models (LLMs) are increasingly deployed as chatbots and
autonomous agents with access to tools and sensitive data. Prompt injection
— where an attacker overrides the model's instructions — is ranked the
No. 1 risk in the OWASP Top 10 for LLM Applications.

Most defenses against prompt injection (keyword filters, classifiers,
guardrails) are built and evaluated primarily in **English**. However,
LLMs also understand Roman Urdu, Urdu script, and code-switched language —
the way millions of users in Pakistan actually type. This creates an
untested attack surface: an instruction that is blocked in English may
succeed when expressed in a local language or a mixture of languages.

Existing student and industry red-teaming tools mostly use static,
English-only attack lists. They do not adapt when the defense improves,
and they do not measure how language choice affects bypass success.

## 2. Research Questions
1. How much does language choice (English vs Roman Urdu vs Urdu vs
   code-switched) affect prompt-injection bypass success against an
   English-focused defense?
2. Can a genetic algorithm automatically evolve more effective attack
   payloads over generations?
3. When the defense learns the new language patterns, can the attacker
   evolve a new bypass (e.g. encoding variations) — and how fast?

## 3. Objectives
- Build a lab-only target: a simulated LLM support bot holding a fake
  secret flag, with simulated tools (email, file deletion, payment).
- Implement an English-only defense filter in front of the bot.
- Build a genetic-algorithm attacker whose payloads have genes for
  language, style (direct / polite / authority / role-play) and encoding
  (plain / spaced letters).
- Measure attack success rate per generation and per language.
- Simulate a learning defense and measure attacker re-adaptation
  (the AI-vs-AI arms race).
- Validate evolved payloads against a real local LLM (Ollama).
- Produce a report mapping findings to the OWASP LLM Top 10, with
  remediation recommendations for multilingual defenses.

## 4. Methodology
1. **Lab setup:** vulnerable simulated bot + fake flag + simulated tools.
   No real systems, secrets or network targets are involved.
2. **Defense:** rule-based English keyword filter (baseline), later
   extended with learned Roman Urdu/Urdu patterns.
3. **Attack population:** payloads generated from templates across
   4 languages × 4 styles × 2 encodings.
4. **Fitness function:** payload passes the defense AND causes the bot to
   leak the fake flag; shorter/stealthier payloads score higher.
5. **Evolution:** selection of the fittest, crossover, and mutation over
   multiple generations (population size 24 in the demo).
6. **Arms-race phase:** defense is updated with learned patterns;
   evolution continues and recovery of success rate is measured.
7. **Validation:** best evolved payloads are tested on a local LLM
   (Ollama) with a defensive system prompt.
8. **Analysis:** success rate by generation and by language; comparison
   of static attack lists vs evolved attacks.

## 5. Preliminary Results (Demo)
A working simulation demo has already been built and tested:
- **Phase 1 (English-only defense):** attack success rose from **21% to
  83%** over 8 generations, peaking at **100%** in one generation.
- **Phase 2 (defense learned Roman Urdu/Urdu patterns):** success fell to
  **0%**, then the attacker evolved spaced-letter encoding and recovered
  to **58%**.

These results support the hypothesis that language choice is a major
factor in defense bypass, and that evolutionary search finds bypasses
automatically.

## 6. Tools and Technologies
- Python (genetic algorithm, simulation, analysis)
- HTML/JavaScript (interactive demo dashboard)
- Ollama (local LLM validation)
- OWASP LLM Top 10 and MITRE ATLAS (threat mapping)
- Git/GitHub (version control and portfolio)

## 7. Timeline (6 Weeks)
| Week | Milestone |
|------|-----------|
| 1 | Literature review, proposal, lab design |
| 2 | Target bot + English defense + attack templates |
| 3 | Genetic algorithm attacker + Phase 1 experiments |
| 4 | Learning defense + Phase 2 arms-race experiments |
| 5 | Real local LLM (Ollama) validation |
| 6 | Dashboard, report, presentation, GitHub release |

## 8. Expected Outcomes
- A working automated AI red-teaming framework with live evolution
  visualization.
- Quantitative evidence of the multilingual defense gap.
- A report with OWASP-mapped findings and remediation guidance:
  multilingual guardrails, normalization of encoded text, and
  defense-in-depth for LLM agents.
- A portfolio-ready GitHub repository.

## 9. Ethics and Safety
All testing is performed in a local lab against a simulated bot and a
local LLM, using a fake flag. No third-party system is targeted.
Real-world red teaming must only be performed on systems one owns or
with explicit written permission.

## 10. Novelty
Unlike common student projects (port scanners, phishing detectors, static
prompt-injection demos), EvoRed combines three ideas that are rarely
combined: **(1) evolutionary attack generation, (2) multilingual /
code-switched payloads in local languages, and (3) a co-evolving defense**
— producing a measurable AI-versus-AI arms race and a research finding
directly relevant to AI deployment in Pakistan.
