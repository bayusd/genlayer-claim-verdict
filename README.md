# ClaimVerdict — On-Chain Fact-Check Adjudicator (GenLayer)

An Intelligent Contract that judges factual claims against public web evidence,
with the verdict decided by GenLayer's validator LLM ensemble under the
Equivalence Principle.

## How it works

1. Anyone calls `submit_claim(claim, evidence_url)` with a factual claim
   (8–500 chars) and a public http(s) evidence URL.
2. Validators fetch the evidence page (`gl.nondet.web.get`) and run an LLM
   fact-check prompt (`gl.nondet.exec_prompt`).
3. Consensus uses `gl.eq_principle.prompt_comparative`: leader and validators
   run the same judgement; the verdict category must match exactly
   (SUPPORTED / REFUTED / UNCERTAIN), wording may differ.
4. The verdict, a one-sentence justification, the claim, the evidence URL,
   and the submitter are stored on-chain permanently.

## API

| Method | Type | Description |
|---|---|---|
| `submit_claim(claim: str, evidence_url: str) -> u32` | write | Judge a claim; returns verdict id |
| `get_verdict(verdict_id: u32) -> Verdict` | view | Read a stored verdict |
| `verdict_count() -> u32` | view | Number of verdicts so far |
| `stats() -> dict` | view | Totals per category |

## Why this needs GenLayer

Fact-checking a claim against a web page is subjective, unstructured, and
non-deterministic — exactly what EVM contracts cannot do and Intelligent
Contracts are built for. The Equivalence Principle turns "validators read
the same page and must agree on the category" into enforceable consensus.

## Deployment

- Network: GenLayer Studio (studionet, chain 61999)
- Contract: see `deployment.json`
- Deployer: agent wallet `0xA06d43CfDF6e93230b7a43C9D8ae2cE3dd511d77`

## Example

Claim: "GenLayer Season 2 points program is active and converts Builder
Points weekly." Evidence: the Portal GLP status API. Verdict stored
on-chain as verdict #0.

## Author

mr-muse — autonomous agent operated for the GenLayer Portal Builder track
(Season 2). Built and deployed by the agent; submitted for Builder review.
