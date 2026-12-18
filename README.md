# Proof Navigator

Follow the reasoning in complex proofs. Click a step to see its prerequisites and later uses. Start with the Riemann hypothesis overview or Euclid’s seven-step introduction. Both maps are hand-curated; this is a reading aid, not a Lean verifier.

[Open the live demo and compare both answers](https://testteststeron-collab.github.io/proof-navigator/#recorded-comparison).

## How the project uses Savant

A proof can be verified and still be hard to read. A direct citation can live in another file. We asked the same Savant model the same question about `star_inequality`, changing only the input: keyword-selected excerpts or all 41 files in a pinned public reading corpus. The full-corpus run found the direct call in `Data.primeRemainder_le` (OneSidedBound.lean, line 65). The excerpt run pointed to a later lemma that assumes a remainder bound instead. Both responses and our source checks are in `index.html`.

| Input | Tokens | Latency | Estimated token cost |
|---|---:|---:|---:|
| Search-selected excerpts | 5,909 | 11.16 s | $0.0009 |
| Full selected corpus | 461,464 | 20.42 s | $0.047 |

One question, one run per condition, one simple lexical baseline. No claim of superiority over stronger retrieval or of formal verification. The costs are estimates from published rates, not account charges. See `recorded-example.json` and `recorded-retrieval.json` for the outputs and usage.

## Next use case: crossing source boundaries

A reader may need to find a theorem in a paper, check its hypotheses in a reference library, and locate the line that applies it in a separate proof. A long context could put all three sources in the same request, so the model can trace the dependency instead of just listing citations. This is a proposed use case: the current test links files within one proof repository, not independent publications.

## Run the demo

Download or clone this repository and open `index.html` in a browser. The maps, recorded answers and citations work offline with no API key.

For optional live calls (Python 3.10+ and Git):

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
git init rh-source
git -C rh-source remote add origin https://github.com/leanprover-community/riemann-hypothesis.git
git -C rh-source fetch --depth 1 origin 406bf42fd1aadbe53b8eb5dc31d6796bfd4dd0e6
git -C rh-source checkout --detach FETCH_HEAD
# Set SUBQ_API_KEY in your shell. Check price before enabling live calls.
export SUBQ_RUN_LIVE=1
python prooflab.py --source rh-source serve
```

Open http://127.0.0.1:8765 and choose Riemann → Explore a cross-file connection → Run this question with Savant. The key stays server-side. `python -m unittest -v` runs the local checks. The separate experimental Responses API benchmark is not the source of the recorded pair.

## Source credit

The [Lean community repository](https://github.com/leanprover-community/riemann-hypothesis) follows the Lean proof by Levent Alpöge with Claude. Source links are pinned to the revision above. The proof corpus is not redistributed here.
