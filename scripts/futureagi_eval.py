#!/usr/bin/env python3
"""Optional adapter; never reports scores unless the real SDK call returns them."""
import json
import os
import sys
from pathlib import Path

if not os.getenv('FI_API_KEY') or not os.getenv('FI_SECRET_KEY'):
    print('BLOCKED: set FI_API_KEY and FI_SECRET_KEY to run Future AGI faithfulness evaluation.', file=sys.stderr)
    raise SystemExit(2)
try:
    from fi.evals import evaluate
except ImportError:
    print('BLOCKED: credentials found, but the optional ai-evaluation SDK is not importable in this environment.', file=sys.stderr)
    raise SystemExit(2)
if len(sys.argv) < 2:
    print('Usage: python3 scripts/futureagi_eval.py <exported-evals.json>', file=sys.stderr)
    raise SystemExit(2)
try:
    cases = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
except (OSError, json.JSONDecodeError) as exc:
    print(f'BLOCKED: cannot read exported eval cases: {exc}', file=sys.stderr)
    raise SystemExit(2)
for case in cases:
    try:
        output = case['output']
        output_text = f"Decision: {output['decision']}\nReply: {output['reply']}"
        context_text = '\n'.join(f"{clause['id']}: {clause['text']}" for clause in case['context'])
        result = evaluate('faithfulness', output=output_text, context=context_text)
        print(json.dumps({'id': case.get('id'), 'result': result}, default=str))
    except Exception as exc:
        print(f"EVALUATION_ERROR {case.get('id', 'unknown')}: {exc}", file=sys.stderr)
        raise SystemExit(1)
