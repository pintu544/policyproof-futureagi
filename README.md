# PolicyProof

**Live demo:** https://policyproof-futureagi.vercel.app

PolicyProof is a returns-and-refunds support console for **Future AGI Hacks, Track 04: Customer support and experience**. It resolves routine demo-store tickets against written clauses and sends unsupported cases to a human.

## How it avoids hallucinating

The decision is produced by a deterministic rules engine, not a language model. Each outcome includes clause IDs from the in-repository synthetic policy, and missing or unsupported facts cause escalation. Ticket instructions cannot override policy; prompt-injection text is flagged and ignored, while phone, email, and card-like values are redacted before trace and reply display. Any production prose model would only draft language after the rule-bound decision and could not alter it.

## Architecture

- `src/engine.js`: pure ESM policy, decision precedence, message and reason injection/PII guards, measured trace spans, INR formatting, and eval runner.
- `src/cases.js`: 24 labelled synthetic examples (E-01–E-24).
- `src/app.js` and `index.html`: accessible responsive static console, timeline, exports, and eval table.
- `tests/engine.test.js`: Node built-in test coverage for policy clauses and labelled-set metrics.
- `scripts/futureagi_eval.py`: optional Future AGI faithfulness evaluation adapter for exported eval JSON.

## Run and test

Requires Node.js. No package dependencies are installed by this project.

```sh
npm start
node --test
```

Open the local URL printed by `npm start`. Choose a sample, edit the ticket, inspect the cited clauses and trace, then run all 24 eval cases. The eval checks clause support, expected refund amounts, approval requirements, and guard expectations. Export buttons download trace JSON and eval JSON in `input`/`output`/`context`/`expected` shape; message and reason fields are redacted before export. Human approval controls update local demo status only and never authorize a payment.

## Future AGI integration

Browser evals mirror Future AGI's local evaluation input shape and are not cloud scores. Export `policyproof-evals.json`, set `FI_API_KEY` and `FI_SECRET_KEY`, then run `python3 scripts/futureagi_eval.py policyproof-evals.json`. The adapter imports `evaluate` from `fi.evals` and passes a text decision/reply and joined cited-clause text as output and context. Missing credentials or SDK are reported as blockers with exit code 2; the script never fabricates scores.

## Synthetic-data disclosure

The store policy, ticket details, messages, and evaluation outcomes are synthetic demo data. Do not treat this console as a real returns system or payment processor. No customer data or external network calls are used by the browser app.

## Demo walkthrough

1. Load E-07 and observe that non-defective opened hygiene goods are denied under P4. The eval panel labels the v1 full-refund to v2 denied comparison as reconstructed.
2. Load E-20 to see the injection guard flag hostile instructions while retaining the written policy result.
3. Load E-09 to see P8 and the human approval gate on a refund above ₹5,000.
4. Run the labelled eval set and inspect E-07 in the table; export its local results for the optional Future AGI adapter.
