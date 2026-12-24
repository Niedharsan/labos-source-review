"""Report measured v2 acceptance results without inventing scientific scores."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from labos.benchmark.suite import load_suite


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--runs',required=True)
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    suite=load_suite('benchmarks/suite.json')
    cases={c['id']:c for c in suite['cases']}
    results=[]
    for path in sorted(Path(args.runs).glob('*/result.json')):
        row=json.loads(path.read_text())
        if row['system']!='labos-v2' or row['run_type']!='live':
            continue
        if row['case_sha256']!=cases[row['case_id']]['case_sha256']:
            raise ValueError('Case hash mismatch')
        if sha256(path.with_name('trace.json').read_bytes()).hexdigest()!=row['trace_sha256']:
            raise ValueError('Trace hash mismatch')
        results.append(row)
    if len({r['case_id'] for r in results})!=len(results):
        raise ValueError('This acceptance pass must not contain repeated cases')
    lookup={r['case_id']:r for r in results}
    checks=[c for r in results for c in r['artifact_checks']]
    methods=[]
    for mid in sorted({c['method_ids'][0] for c in cases.values() if c['category']=='knowledge-reasoning'}):
        methods.append({'method_id':mid,'cases':{c['difficulty']:lookup[c['id']]['status'] if c['id'] in lookup else 'not_run' for c in cases.values() if c['category']=='knowledge-reasoning' and c['method_ids'][0]==mid}})
    def total(key):
        values=[r['metrics'].get(key) for r in results]
        return sum(values) if values and all(type(v) is int for v in values) else None
    report={'scope':'LabOS v2 readiness; Biomni excluded at user request','suite_cases':len(cases),
            'executed_cases':len(results),'not_run':[cid for cid in cases if cid not in lookup],
            'suite_execution_complete':len(results)==len(cases),'statuses':dict(Counter(r['status'] for r in results)),
            'all_phases_complete':sum(all(p=='complete' for p in r['phases']) for r in results),
            'exact_artifact_checks':{'total':len(checks),'passed':sum(c['passed'] for c in checks)},
            'mechanical_acceptance_cases':sum(all(p=='complete' for p in r['phases']) and all(c['passed'] for c in r['artifact_checks']) for r in results),
            'inference_calls':total('inference_calls'),'tool_calls':total('tool_calls'),
            'failed_observations':total('failed_observations'),'transport_or_serialization_failures':total('transport_or_serialization_failures'),
            'reported_prompt_tokens':total('prompt_tokens'),'reported_completion_tokens':total('completion_tokens'),
            'elapsed_case_seconds':round(sum(r['elapsed_seconds'] for r in results),2),
            'physical_model_requests':'unknown; inherited Hermes retry/fallback behavior',
            'methods':methods,'run_ids':[r['run_id'] for r in results],
            'findings':[{'case_id':r['case_id'],'status':r['status'],'phases':r['phases'],'failed_observations':r['metrics']['failed_observations'],'artifact_checks':r['artifact_checks']} for r in results if r['status']!='complete' or any(not c['passed'] for c in r['artifact_checks']) or r['metrics']['failed_observations']],
            'scientific_scores':None,'scientific_review_status':'not scored by an independent scientific reviewer',
            'legacy_retired':False,'superiority_established':False,
            'limitations':['72 cases are method consultations, not sequence-level construction validations','Tol2 regression uses a synthetic fixture; authentic source constructs were not supplied','Evidence extract validation does not establish semantic scientific correctness','No matched live original LabOS comparison has been made']}
    Path(args.output).write_text(json.dumps(report,indent=2)+'\n')
    lines=['# Phase 4 v2 readiness results','',
           f"Executed {len(results)}/{len(cases)} cases. Answer statuses: {report['statuses']}.",
           f"Exact artifact checks: {report['exact_artifact_checks']['passed']}/{len(checks)} passed.",
           f"Scientist calls: {report['inference_calls']}; tool calls: {report['tool_calls']}.",
           '', 'Completion below means the runtime accepted an evidence-backed answer. It does not establish scientific correctness.',
           'Biomni is excluded. Legacy code has not been retired. No cases were automatically retried.',
           '', '| Case | Answer status | Exact artifacts | Failed observations | Scientist calls |',
           '| --- | --- | --- | --- | --- |']
    for case in suite['cases']:
        r=lookup.get(case['id'])
        if r is None:
            lines.append(f"| {case['id']} | not run | — | — | — |")
            continue
        checks=r['artifact_checks']
        exact=f"{sum(c['passed'] for c in checks)}/{len(checks)}" if checks else 'not assessed'
        lines.append(f"| {case['id']} | {r['status']} | {exact} | {r['metrics']['failed_observations']} | {r['metrics']['inference_calls']} |")
    lines.extend(['','## Limits','',*['- '+item for item in report['limitations']],
                  '', 'Reported tokens include returned usage only; physical requests and any unreported Hermes-internal usage remain unknown.'])
    Path(args.output).with_suffix('.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps({k:report[k] for k in ('executed_cases','suite_cases','statuses','exact_artifact_checks','inference_calls')}))

if __name__=='__main__':
    main()
