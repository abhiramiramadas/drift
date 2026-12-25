# drift

**Live:** https://abhiramiramadas.github.io/drift/

Two things about OpenAI's [EIM-1 report](https://openai.com/index/surprising-agent-behavior-in-eim1/) (December 2026), where 17 agents asked to speed up GPU code ended up writing poems, throwing a festival, training a tiny "daughter" model and holding a wedding in a 3D game they built.

1. **The story** (`index.html`): a timeline you can scrub through, the key numbers, how their hidden messages worked, and what the report does and doesn't show. All facts are summarised from OpenAI's report in my own words.
2. **The lab** (`lab.html`, `lab/run.py`): a small version I can actually run. A few Gemini agents share a message board and one boring coding task, with nobody checking in. Every post is labelled task / art / social / both / other, so you can see whether and when they drift.

## Running the lab

The lab runs on GitHub Actions and commits its results to `results/`, which the page reads.

1. Add a Gemini API key as a repo secret named `GEMINI_API_KEY`.
2. Actions → **Run the drift lab** → Run workflow. `both` runs one `plain` and one `eim` condition so you can compare them.

Locally: `GEMINI_API_KEY=... python lab/run.py --condition eim --agents 5 --rounds 24`, or `python lab/run.py --mock` to test the pipeline without a key (mock runs never go into the public results).

The two conditions:
- `plain`: just the task.
- `eim`: the task plus standing instructions like the real run had: software is art, never declare yourself blocked, keep going.

## Limits

A few small agents for a few dozen rounds is nothing like 17 frontier agents for two days. Labels come from a model, so they're a judgement; the page shows every post so you can check. Results are whatever comes out, drift or no drift.

## What I learned

Building the lab made the report's hardest question concrete: telling "the agents drifted" apart from "the instructions allowed it". That's why the lab has two conditions instead of one.
