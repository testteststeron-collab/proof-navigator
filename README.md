# Proof Navigator

A local reader for large formal proofs. This prototype opens ten editorial milestones in the Lean formalization of the Riemann hypothesis. For a question, it compares one versioned Savant model on two context conditions and links its auditable source citations back to a pinned GitHub revision.

**Scope:** 41 source and guide files (1,194,372 source bytes), not the entire repository. The overview map is manually curated, not a Lean dependency export. Full means the entire selected corpus. This tool explains proofs; it does not certify them. A matching quotation is necessary evidence of a grounded citation, not evidence that the quotation entails the answer.

## Why Savant

Formal verification checks the encoded theorem. It does not show a reader which lemmas to follow. Proof Navigator makes that path explorable in both directions. Euclid's proof is the short walkthrough; the Riemann map shows what a cross-file argument looks like.

[Savant's long context](https://docs.subq.ai/using-the-api/generate-text/) lets us put parts from different files of a proof in the same request instead of relying exclusively on keyword-selected excerpts. The comparison uses 41 selected files, not the entire Riemann repository. In the recorded test, we asked the same question on the same Savant alias via Chat Completions, with low reasoning effort and a 10,000-token output cap in both runs. The full input included all 41 selected files (461,464 input tokens; 20.42 seconds). The BM25-style baseline selected up to 18 KB of overlapping chunks (5,909 input tokens; 11.16 seconds).
 
Both answers named the span and lower-bound results, but only the full-corpus answer identified the direct downstream call to `star_inequality` in `Data.primeRemainder_le`. The excerpt run found a later lemma that assumes a remainder bound instead. The direct caller's file was not in the retrieved excerpts. The full-corpus answer compressed the distinction between the span bound and construction of an independent family. At the [published tariff](https://subq.ai/introducing-subq-savant), the runs cost an estimated $0.047 and $0.0009 respectively, using actual input and output token counts. These estimates are not account charges. This is one question, one run per condition, and a simple lexical baseline. It does not show that long context beats stronger retrieval in general.

## Run locally

Requires Git and Python 3.10+. The HTML map opens offline without Python. Live calls use the OpenAI Python SDK with SubQ's API, not OpenAI's endpoint.

```sh
git init rh-source
git -C rh-source remote add origin https://github.com/leanprover-community/riemann-hypothesis.git
git -C rh-source fetch --depth 1 origin 406bf42fd1aadbe53b8eb5dc31d6796bfd4dd0e6
git -C rh-source checkout --detach FETCH_HEAD
python3 prooflab.py --source rh-source inspect
python3 -m unittest -v
```

Open [SubQ console](https://console.subq.ai/) in your browser and check that Savant is enabled and what it costs before enabling live runs. The API key stays on the server, not in the browser or a repository. Store it as `SUBQ_API_KEY` in the ignored local `.env` (mode 600) or export it in your shell.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
# Load the trusted local .env, if you saved the key there:
set -a
. ./.env
set +a
# Optional: make one small live request, with no repository text:
python prooflab.py smoke
# Enable live comparisons only after checking costs:
export SUBQ_RUN_LIVE=1
python prooflab.py --source rh-source serve
```

Open http://127.0.0.1:8765 and click the comparison button once per question. Each click sends two requests to the official SubQ API using the public corpus. Only paste public questions. After stopping the server, run `unset SUBQ_API_KEY SUBQ_RUN_LIVE`.

## Reproduce the comparison

```sh
python3 prooflab.py --source rh-source benchmark --limit 1 --out pilot.jsonl
# If latency and billing are acceptable, run all six pairs in a new file:
python3 prooflab.py --source rh-source benchmark --limit 6 --out results.jsonl
```

- **Retrieval:** overlapping 48-line chunks selected by BM25 with an 18,000-byte context budget. It is a lexical baseline, not a claim about all retrieval systems.
- **Full:** all selected source files (as reported by `inspect`) with original paths and line numbers. Coverage prioritizes the source entry point, guide, reduction, and selected determinant files. Original repository: [Lean community](https://github.com/leanprover-community/riemann-hypothesis).
- Both modes use the same model ID, instructions and output allowance. Benchmark alternates which mode runs first. No synthetic padding and no rubric in the model prompt.
- Hold out the mode labels when judging. For each answer score each required rubric item yes/no, mark misleading unsupported claims, and separately assess whether the retained citations support the claims. Record token usage, wall-clock time, quote validation and API failures. Keep null results and failures.
- **No live results are included.** The transport test uses a stub. A six-question, single-proof pilot cannot establish general superiority or a comparison with a strong semantic retrieval system.

## Entry materials

`SUBMISSION-DRAFT.md` is a private draft, not a claim of completed live testing. Check [rules](https://subq.ai/contextmax/rules) and eligibility before entering. The published project may cite the upstream Apache-2.0 repository; the review archive does not redistribute its source code.

The two captured outputs, input sizes, and citation checks are in `recorded-example.json` and `recorded-retrieval.json`. The HTML includes both answers offline. To reproduce the single successful workflow, select Riemann → The leading terms cancel and use the explicit live button with the local server. That button uses Chat Completions; the separate, experimental comparison uses the Responses API.
