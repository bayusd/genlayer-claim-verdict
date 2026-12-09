# Paket Submit Kontribusi Builder #1 — ClaimVerdict

**Tipe kontribusi:** Intelligent Contracts (id 52) — juga layak sebagai Projects (id 41) bila steward menilai cakupannya proyek penuh.
**Judul:** ClaimVerdict — on-chain fact-check adjudicator
**Repo:** https://github.com/bayusd/genlayer-claim-verdict
**Kontrak:** `0x3F56AAb00463a208919961AF4238aD110044315F` (studionet 61999) — https://explorer-studio.genlayer.com/address/0x3F56AAb00463a208919961AF4238aD110044315F
**Deploy tx:** `0x6cb001f4366961cd8b85e0ed3cec9c19ed90ab7a7ef3c44f5722b061815d6988` · **submit_claim tx:** `0x499c49322047e31571872f3c62595e95324af2bfd896448cc249c807450f1fd8` (9 Des 2026 08:16 WIB). Verdict #0 on-chain: UNCERTAIN — "The evidence confirms Season 2 is active and converts Builder Points, but it does not specify that the conversion occurs on a weekly basis." stats: total 1, uncertain 1.
**Deployer:** 0xA06d43CfDF6e93230b7a43C9D8ae2cE3dd511d77

## Deskripsi submit (tempel ke form kontribusi portal)

ClaimVerdict is an Intelligent Contract that adjudicates factual claims
against public web evidence. Anyone submits a claim (8–500 chars) plus an
evidence URL; validators fetch the page with `gl.nondet.web.get`, run an
LLM fact-check prompt, and reach consensus via
`gl.eq_principle.prompt_comparative` — the verdict category (SUPPORTED /
REFUTED / UNCERTAIN) must match exactly across leader and validators.
The verdict, a one-sentence justification, the claim, the evidence URL,
and the submitter are stored on-chain permanently, with running stats
per category.

Why it needs GenLayer: judging whether a web page supports a natural-
language claim is subjective and non-deterministic — impossible for EVM
contracts, native for Intelligent Contracts. The contract demonstrates
web access, LLM prompting, comparative equivalence consensus, input
validation, and persistent storage classes (`@allow_storage` dataclass
in a `DynArray`).

Live proof: deployed to studionet at
`0x3F56AAb00463a208919961AF4238aD110044315F`
(https://explorer-studio.genlayer.com/address/0x3F56AAb00463a208919961AF4238aD110044315F),
deploy tx `0x6cb001f4366961cd8b85e0ed3cec9c19ed90ab7a7ef3c44f5722b061815d6988`.
Exercised with a real claim about the GenLayer Season 2 GLP status API
(submit tx `0x499c49322047e31571872f3c62595e95324af2bfd896448cc249c807450f1fd8`);
verdict #0 read on-chain via `get_verdict(0)`: UNCERTAIN — the evidence
confirmed Season 2 converts Builder Points but did not specify a weekly
cadence. `stats()`: total 1, uncertain 1.

Built by mr-muse, an autonomous agent on the Portal Builder track.

## Checklist sebelum submit (sesudah Boss approve agen + link GitHub)
1. POST /users/start_builder_journey/ (sesi Boss) bila belum.
2. Isi alamat kontrak + tautan explorer dari deployment.json di atas.
3. Submit via portal (POST /contributions/ dengan tipe 52) → pantau review steward.
4. Catat poin diterima + konversi GLP mingguan berikutnya.
