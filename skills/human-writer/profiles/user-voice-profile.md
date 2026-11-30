# Personal Voice Profile (Example Template — Calibrate with Your Own Sample)

> **Baseline Source**: Example placeholder profile (`academic` register) — run `voice_profiler.py` on your own writing sample to calibrate | **Last Updated**: 2026-11-30  
> **Machine-Readable Metrics**: [user-voice-metrics.json](user-voice-metrics.json)

## 1. Core Syntactic DNA (Customize to Match Your Writing)

- **Punctuation Fingerprint**:
  - **Em-dashes (`—`)**: `0.0 / 1k` → Avoid em-dashes; prefer commas, parentheses (sparingly), or clean periods.
  - **Semicolons (`;`) & Colons (`:`)**: `0.0 / 1k` → Prefer two clear sentences over heavy punctuation.
  - **Exclamation marks (`!`) & Rhetorical questions (`?`)**: `0.0 / 1k` → Keep prose composed and understated.
  - **Commas**: `~40 / 1k` → Clean, standard clause punctuation.
- **Lexical Honesty (Zero Thesaurus Showboating)**:
  - Direct, unpretentious English; zero Tier-1 AI hype words (`delve`, `tapestry`, `pivotal`, `transformative`, `profound`, `underscore`, `showcase`).
- **Reasoning Style**:
  - Claim → concrete example → nuance / boundary condition → grounded conclusion.

## 2. Calibrating Your Own Profile

Run `voice_profiler.py` on 1–3 authentic writing samples you wrote yourself:
```bash
python3 ~/.gemini/skills/human-writer/scripts/voice_profiler.py <your-sample.txt> \
  --register <narrative|casual|professional|academic> \
  --out-json ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json \
  --merge
```
Then replace Section 1 above with your own measured syntactic DNA and register guidelines.
