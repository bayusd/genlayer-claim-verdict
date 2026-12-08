# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
"""
ClaimVerdict — an on-chain fact-check adjudicator for GenLayer.

Anyone can submit a factual claim together with a public evidence URL.
The contract fetches the evidence page, asks the validator LLM ensemble
whether the evidence supports the claim, and stores a consensus verdict:
SUPPORTED, REFUTED, or UNCERTAIN — with a one-sentence justification.

Consensus uses the Equivalence Principle with a comparative prompt:
leader and validators each run the same judgement task, and their
results must agree on the verdict category (wording may differ).

Original work by mr-muse (GenLayer Portal Builder track, Season 2).
"""

from genlayer import *
from dataclasses import dataclass


@allow_storage
@dataclass
class Verdict:
    claim: str
    evidence_url: str
    submitter: str
    verdict: str        # SUPPORTED | REFUTED | UNCERTAIN
    justification: str  # one sentence, as agreed by consensus


class ClaimVerdict(gl.Contract):
    verdicts: DynArray[Verdict]
    total_supported: u32
    total_refuted: u32
    total_uncertain: u32

    def __init__(self):
        self.total_supported = u32(0)
        self.total_refuted = u32(0)
        self.total_uncertain = u32(0)

    @gl.public.write
    def submit_claim(self, claim: str, evidence_url: str) -> u32:
        """Judge `claim` against the page at `evidence_url`; returns the verdict id."""
        claim = claim.strip()
        evidence_url = evidence_url.strip()
        if len(claim) < 8 or len(claim) > 500:
            raise gl.vm.UserError("claim must be 8-500 characters")
        if not (evidence_url.startswith("https://") or evidence_url.startswith("http://")):
            raise gl.vm.UserError("evidence_url must be an http(s) URL")

        def judge() -> str:
            response = gl.nondet.web.get(evidence_url)
            page_text = response.body.decode("utf-8", errors="ignore")[:6000]
            prompt = f"""You are a strict fact-checker. Decide whether the EVIDENCE supports the CLAIM.

CLAIM: {claim}

EVIDENCE (web page text, may be truncated):
<evidence>
{page_text}
</evidence>

Answer with exactly two lines:
Line 1: one of SUPPORTED, REFUTED, UNCERTAIN
Line 2: one sentence (max 200 characters) justifying the verdict from the evidence only.

Rules: SUPPORTED only if the evidence directly confirms the claim. REFUTED only if the
evidence directly contradicts it. Otherwise UNCERTAIN. Do not use outside knowledge."""
            return gl.nondet.exec_prompt(prompt)

        result = gl.eq_principle.prompt_comparative(
            judge,
            "The verdict category on line 1 (SUPPORTED, REFUTED, or UNCERTAIN) must be identical. "
            "Line 2 wording may differ but must cite the same decisive fact from the evidence.",
        )

        lines = [ln.strip() for ln in result.strip().splitlines() if ln.strip()]
        category = lines[0].upper() if lines else "UNCERTAIN"
        if category not in ("SUPPORTED", "REFUTED", "UNCERTAIN"):
            category = "UNCERTAIN"
        justification = lines[1][:200] if len(lines) > 1 else "No justification returned."

        verdict_id = u32(len(self.verdicts))
        self.verdicts.append(Verdict(
            claim=claim,
            evidence_url=evidence_url,
            submitter=str(gl.message.sender_address),
            verdict=category,
            justification=justification,
        ))
        if category == "SUPPORTED":
            self.total_supported += u32(1)
        elif category == "REFUTED":
            self.total_refuted += u32(1)
        else:
            self.total_uncertain += u32(1)
        return verdict_id

    @gl.public.view
    def get_verdict(self, verdict_id: u32) -> Verdict:
        return self.verdicts[verdict_id]

    @gl.public.view
    def verdict_count(self) -> u32:
        return u32(len(self.verdicts))

    @gl.public.view
    def stats(self) -> dict:
        return {
            "total": int(len(self.verdicts)),
            "supported": int(self.total_supported),
            "refuted": int(self.total_refuted),
            "uncertain": int(self.total_uncertain),
        }
