# DESIGN — PolicyProof

Stack: dependency-free static app (HTML/CSS/ES modules) + Node test runner. Deploys to Vercel
as static; zero build step = zero demo-day build risk. Core logic in `src/engine.js` (pure,
shared by UI and tests), eval cases in `src/cases.js`, UI in `index.html` + `src/app.js`.

Architecture:
- engine.js: POLICY clauses, decide(ticket) -> {decision, amount, clauses[], reply, confidence,
  escalate, guards:{injection,pii[]}, spans[]}; runEvals(cases) -> metrics + per-case results;
  redactPII(text); detectInjection(text).
- Spans mirror Future AGI trace shape: {name, kind: agent|tool|guard|eval, ms, input, output, status}.
- scripts/futureagi_eval.py: optional real Future AGI run (ai-evaluation evaluate("faithfulness"))
  when FI_API_KEY/FI_SECRET_KEY exist; exits with clear message otherwise. Never fakes scores.

Visual: dark ops-console, one accent (emerald = approved/grounded, amber = escalate, red = denied/
guard). Left: ticket form + presets. Centre: decision card + cited clause + reply. Right/below:
trace timeline, eval panel with metric bars + per-case table, eval-caught changelog.
No stock imagery, no emoji icons (inline SVG only), system font stack + mono for traces/amounts.
Synthetic-data label visible in header. Amounts in ₹ with Indian digit grouping.
