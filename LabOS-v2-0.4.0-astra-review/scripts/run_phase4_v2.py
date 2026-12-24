"""One explicit, serial Phase 4 pass; never retries or repeats saved cases."""
import argparse
import json
from pathlib import Path
from labos.benchmark.suite import load_suite
from labos.benchmark.runner import run_case
from labos.provider import provider_from_env


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True)
    parser.add_argument('--max-steps',type=int,default=12)
    parser.add_argument('--max-output-tokens',type=int,default=4096)
    args=parser.parse_args()
    if min(args.max_steps,args.max_output_tokens)<1:
        parser.error('Budgets must be positive')
    output=Path(args.output)
    output.mkdir(parents=True,exist_ok=True)
    suite=load_suite('benchmarks/suite.json')
    cases=sorted(suite['cases'],key=lambda c:(c['category']=='knowledge-reasoning',c['id']))
    if any(not p.with_name('result.json').exists() for p in output.glob('*/state.sqlite3')):
        raise ValueError('An interrupted case has no final record. Review it manually before any further inference; no automatic replay.')
    saved=[json.loads(p.read_text()) for p in output.rglob('result.json')]
    completed={r['case_id'] for r in saved}
    provider=provider_from_env()
    if provider.identity.get('cli_provider')!='openai-codex':
        raise ValueError('Phase 4 requires the configured proven Codex provider')
    provider.max_output_tokens=args.max_output_tokens
    provider.timeout=120
    failures=0
    try:
        for case in cases:
            if case['id'] in completed:
                continue
            result=run_case(case,output,provider,args.max_steps)
            print(json.dumps({'case':case['id'],'status':result['status'],'calls':result['metrics']['inference_calls'],'artifact_checks':result['artifact_checks']}),flush=True)
            failures=failures+1 if result['metrics']['transport_or_serialization_failures'] else 0
            if failures>=3:
                print('Stopped after three consecutive transport/serialization failures; no retries.',flush=True)
                break
    finally:
        provider.close()

if __name__=='__main__':
    main()
