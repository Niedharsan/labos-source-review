import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
from ..provider import ChatProvider,provider_from_env
from .suite import load_suite,make_suite
from .runner import run_case,import_external
from .evaluate import comparison
from .fixtures import run_fixtures,archive_history


def main():
    parser=argparse.ArgumentParser(description='Phase 4 benchmarking, isolated from scientist decisions')
    parser.add_argument('--suite',default='benchmarks/suite.json')
    commands=parser.add_subparsers(dest='command',required=True)
    commands.add_parser('list')
    fixtures=commands.add_parser('fixtures')
    fixtures.add_argument('--reference',required=True)
    fixtures.add_argument('--baseline',default='docs/reference-baseline.json')
    fixtures.add_argument('--output',required=True)
    fixtures.add_argument('--history-dir')
    build=commands.add_parser('build-suite')
    build.add_argument('--output',required=True)
    run=commands.add_parser('run-v2')
    run.add_argument('--case',action='append',required=True,help='Exact case ID; repeat for explicitly selected cases')
    run.add_argument('--output',required=True)
    run.add_argument('--provider',choices=('hermes_cli','chat-completions'),help='Use configured Hermes bridge or an explicitly configured HTTP endpoint')
    run.add_argument('--base-url',default=os.environ.get('LABOS_BASE_URL'))
    run.add_argument('--model',default=os.environ.get('LABOS_MODEL'))
    run.add_argument('--max-steps',type=int,default=12)
    run.add_argument('--max-tokens',type=int,default=4096)
    run.add_argument('--think',choices=('default','on','off'),default='default',help='Optional Ollama thinking extension; recorded as a benchmark condition')
    run.add_argument('--temperature',type=float,default=0)
    run.add_argument('--timeout',type=int,default=120)
    run.add_argument('--repeat',type=int,default=1)
    run.add_argument('--sandbox-image',default='labos-science:phase2')
    report=commands.add_parser('report')
    report.add_argument('--runs',required=True)
    report.add_argument('--systems',nargs='+',choices=('labos-v2','old-labos','biomni'),default=['labos-v2','old-labos'],help='Systems in the current comparison; Biomni is excluded by default')
    report.add_argument('--reviews')
    report.add_argument('--output',required=True)
    external=commands.add_parser('import-external')
    external.add_argument('--case',required=True)
    external.add_argument('--system',choices=('old-labos','biomni'),required=True)
    external.add_argument('--trace',required=True)
    external.add_argument('--result',required=True)
    external.add_argument('--identity',required=True,help='JSON file with model/endpoint identity')
    external.add_argument('--conditions',required=True,help='JSON file describing resources, budget, repetitions and input delivery')
    external.add_argument('--output',required=True)
    args=parser.parse_args()
    if args.command=='build-suite':
        result=make_suite()
        Path(args.output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        print(json.dumps({'cases':len(result['cases'])}))
        return
    suite=load_suite(args.suite)
    lookup={c['id']:c for c in suite['cases']}
    if args.command=='fixtures':
        result=run_fixtures(args.reference,args.suite,args.baseline,args.output)
        if args.history_dir:
            archive_history(args.reference,args.history_dir)
        print(json.dumps({'old_passed':result['old_passed'],'v2_passed':result['v2_passed'],'not_live_ai_comparison':True}))
        return
    if args.command=='list':
        result=[{'id':c['id'],'difficulty':c['difficulty'],'category':c['category']} for c in suite['cases']]
    elif args.command=='run-v2':
        if min(args.repeat,args.max_steps,args.max_tokens,args.timeout)<1:
            parser.error('Budgets and repetitions must be positive')
        if any(cid not in lookup for cid in args.case):
            parser.error('Unknown case ID')
        if args.provider=='hermes_cli' or (args.provider is None and not args.base_url):
            from ..hermes_provider import HermesCliAgentProvider
            provider=provider_from_env()
            if args.provider=='hermes_cli' and not isinstance(provider,HermesCliAgentProvider):
                parser.error('Hermes requested but current configuration selects HTTP; configure LABOS_PROVIDER=hermes_cli')
            if args.model and args.model!=provider.model:
                parser.error('Benchmark model must match the configured provider')
            provider.timeout=args.timeout
            provider.max_output_tokens=args.max_tokens
        else:
            if not args.base_url or not args.model:
                parser.error('HTTP provider requires --base-url and --model')
            provider=ChatProvider(args.base_url,args.model,os.environ.get('LABOS_API_KEY'),args.timeout,args.max_tokens,args.temperature,None if args.think=='default' else args.think=='on')
        for repeat in range(1,args.repeat+1):
            for cid in args.case:
                result=run_case(lookup[cid],args.output,provider,args.max_steps,args.sandbox_image,repeat)
                print(json.dumps(result),flush=True)
        return
    elif args.command=='report':
        runs=[]
        for p in sorted(Path(args.runs).rglob('result.json')):
            row=json.loads(p.read_text())
            if sha256(p.with_name('trace.json').read_bytes()).hexdigest()!=row['trace_sha256']:
                raise ValueError('Recorded trace hash changed')
            runs.append(row)
        reviews=json.loads(Path(args.reviews).read_text()) if args.reviews else []
        result=comparison(suite,runs,reviews,systems=tuple(args.systems))
        Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({'case_count':result['case_count'],'matched_selected_system_cases':result['matched_selected_system_cases'],'retirement_ready':False}))
        return
    else:
        if args.case not in lookup:
            parser.error('Unknown case ID')
        result=import_external(lookup[args.case],args.system,args.trace,args.result,json.loads(Path(args.identity).read_text()),json.loads(Path(args.conditions).read_text()),args.output)
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
