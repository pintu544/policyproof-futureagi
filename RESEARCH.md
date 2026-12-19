# Future AGI Hacks — live research (19 Dec 2026)

Sources (fetched live 19 Dec 2026):
- Official event page: https://spaces.geekroom.co.in/hackathons/future-agi-hacks
- Participant guide PDF: https://spaces.geekroom.co.in/images/programs/future-agi-hacks/participant-guide.pdf
- Future AGI docs (built-in evals): https://docs.futureagi.com/docs/evaluation/builtin
- Future AGI OSS: https://github.com/future-agi/future-agi

## Verified facts
- Geek Room × Future AGI, online global, free, solo or team 1–4. Registered solo as Tech Bro (17 Dec, per memory).
- Build 15 Dec 2026 → submit 7 Jan 2027 23:59 IST on Spaces dashboard. Registrations close 31 Dec.
- Round 1 mentoring/elimination 9–10 Jan; final judging 16 Jan.
- Prize pool $500 / ₹50,000: winner ₹25,000, 1st runner-up ₹15,000, 2nd runner-up ₹10,000. Real cash.
- 279 registered at fetch time.
- Theme: "AI agents hallucinate. Build ones that don't."
- Six tracks: 01 Real business problems; 02 Engineering at enterprise scale; 03 Hiring and people;
  04 Customer support and experience; 05 Research and knowledge work; 06 Open innovation.
- Judging: Real problem/value 25% · Works live 25% · Doesn't hallucinate 25% · Agent design
  (tools, memory, planning, human approval) 25% · Bonus +10 for Future AGI tracing+evals shown in demo.
- Submission checklist: public GitHub repo + clear README, setup steps, 2–3 min demo video,
  track/stack/problem, screenshots of Future AGI traces/evals (bonus), one paragraph on anti-hallucination.
- Bonus proof required: trace of one full run step-by-step; evals on a small test set with scores;
  one thing fixed because a trace/eval showed it was wrong.
- FAQ says every submission uses Future AGI to evaluate/guard/observe; guide frames tracing+evals as +10 bonus.
  Treat as required in practice: ship trace + eval surfaces and a real Future AGI integration path.
- Future AGI eval templates relevant here: faithfulness/groundedness/context adherence, hallucination
  detection, PII detection, prompt-injection, task completion, citation quality. Inputs: input/output/context/expected.

## Concept scoring (judging-weighted, /100 before bonus)
Weights: value 25, works-live demoability 25, anti-hallucination proof 25, agent design 25.

| Concept | Track | Value | Live | No-halluc. | Agent | Total | Note |
|---|---|---:|---:|---:|---:|---:|---|
| PolicyProof: returns/refunds agent that follows policy exactly, cites clause, abstains/escalates | 04 | 23 | 24 | 25 | 22 | **94** | Guide literally lists "returns and refunds agent that follows policy exactly"; decision is checkable, eval set is objective |
| Research crew with fact-checker approving every claim | 05 | 20 | 18 | 23 | 22 | 83 | Crowded; live sources flaky in demo; claim-check quality hard to prove in 3 min |
| PR reviewer checking team rules | 02 | 21 | 19 | 19 | 20 | 79 | Needs real repo access; generic-reviewer fatigue; overlaps prior lanes |
| WhatsApp shop order assistant with owner approval | 01 | 22 | 16 | 18 | 21 | 77 | No real WhatsApp channel in demo; payments risk |
| Hiring screener explaining scores | 03 | 18 | 20 | 17 | 18 | 73 | Fairness scrutiny; judges probe bias; weak anti-hallucination proof |
| Invoice/payment follow-up agent | 01 | 20 | 17 | 18 | 19 | 74 | Needs mailbox/payment rails; demo reads as automation, not agent |

Winner: **PolicyProof (Track 04)**. Deterministic policy engine = the anti-hallucination story is
structural, not a prompt promise. Every decision cites a real clause or escalates; a 24-case
synthetic eval set runs live in the browser so judges see scores, not claims.

## Honesty constraints
- Demo store, orders and policy are synthetic and labelled as such. No real customer data.
- Local evals mirror Future AGI template names/shapes; they are NOT Future AGI cloud scores.
  Real bonus screenshots need a Future AGI account key (FI_API_KEY/FI_SECRET_KEY) — script provided,
  blocker named in submission pack. Never claim cloud traces that did not run.
- Resolve-rate numbers come only from the labelled synthetic test set.
