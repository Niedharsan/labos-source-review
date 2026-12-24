"""Read-only old/v2 low-level checks; never labeled live AI benchmarks."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
from ..toolbox.molecular import restriction_map
from ..toolbox.sequence import find_motif
from ..toolbox.primitives import reverse_complement
from .suite import load_suite

MAP_CASES=[
 {'id':'normal-ecori','sequence':'AAAAGAATTCTTTT','enzymes':['EcoRI'],'topology':'linear','expected_top_cuts':[5]},
 {'id':'extra-discarded-sites','sequence':'GAATTCAAAAGAATTCTTTGAATTC','enzymes':['EcoRI'],'topology':'linear','expected_top_cuts':[1,11,20]},
 {'id':'alternative-sites','sequence':'AAAAGAATTCTTTTGGATCCAAAA','enzymes':['EcoRI','BamHI'],'topology':'linear','expected_top_cuts':[5,15]},
 {'id':'circular-origin-site','sequence':'ATTCAAAAGA','enzymes':['EcoRI'],'topology':'circular','expected_top_cuts':[9]},
]


def check_reference(root,baseline):
    root=Path(root).resolve()
    actual={'head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=root).decode().strip(),
            'status':subprocess.check_output(['git','status','--porcelain'],cwd=root).decode(),
            'diff_sha256':sha256(subprocess.check_output(['git','diff','HEAD','--binary'],cwd=root)).hexdigest()}
    if actual['head']!=baseline['reference_head'] or actual['status']!=baseline['working_tree_status'] or actual['diff_sha256']!=baseline['tracked_diff_sha256']:
        raise ValueError('Old LabOS no longer matches the saved baseline; do not silently replace benchmark conditions')
    return actual


def run_fixtures(reference,suite_path,baseline_path,output):
    root=Path(reference).resolve()
    baseline=json.loads(Path(baseline_path).read_text())
    before=check_reference(root,baseline)
    code=('import json,sys; from app.services.restriction_engine import predict_digest; '
          'cases=json.load(sys.stdin); print(json.dumps([predict_digest(c["sequence"],c["enzymes"],topology=c["topology"])["top_strand_cut_positions_0based"] for c in cases]))')
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(root/'backend')}
    python=root/'.venv/bin/python'
    process=subprocess.run([str(python),'-c',code],input=json.dumps(MAP_CASES),capture_output=True,text=True,env=env,timeout=60,check=True)
    old=json.loads(process.stdout)
    rows=[]
    for case,cuts in zip(MAP_CASES,old,strict=True):
        v2=restriction_map(case['sequence'],case['enzymes'],case['topology'])
        v2_cuts=sorted({site['top_cut_0based'] for enzyme in v2['enzymes'] for site in enzyme['sites']})
        rows.append({'case':case,'old_top_cuts':sorted(cuts),'v2_top_cuts':v2_cuts,
                     'old_pass':sorted(cuts)==case['expected_top_cuts'],'v2_pass':v2_cuts==case['expected_top_cuts']})
    suite=load_suite(suite_path)
    case=next(c for c in suite['cases'] if c['id']=='regression.coro1a-tol2-revision')
    seq=case['inputs']['sequence']
    refs=case['followups'][0]['inputs']
    evidence={name:find_motif(seq,refs['canonical_'+name+'_arm'],'circular',True)['definite_hits'] for name in ('left','right')}
    expected=case['oracle']['checks'][0]['expected']
    assert seq[200:240]==reverse_complement(refs['canonical_left_arm'])
    assert seq[700:740]==reverse_complement(refs['canonical_right_arm'])
    assert expected==seq[740:]+seq[:200]
    assert all(evidence[name][0]['orientation']=='-' for name in evidence)
    after=check_reference(root,baseline)
    result={'run_type':'deterministic-fixtures','not_live_ai_comparison':True,'mapping_rows':rows,
            'old_passed':sum(r['old_pass'] for r in rows),'v2_passed':sum(r['v2_pass'] for r in rows),
            'synthetic_tol2':{'authentic_coro1a_inputs':False,'arm_matches':evidence,'active_forward_coordinate_interval':[740,1400],
                             'expected_cargo_sequence_sha256':sha256(expected.encode()).hexdigest(),
                             'circular_orientation_check_passed':True},'reference_before':before,'reference_after':after}
    Path(output).write_text(json.dumps(result,indent=2)+'\n')
    return result


def archive_history(reference,output):
    root=Path(reference)
    name='biomni_coro1a_gfp_rubicon_run.md'
    source=root/name
    if not source.exists():source=root/'biomni-runs'/name
    data=source.read_bytes()
    out=Path(output)
    out.mkdir(parents=True,exist_ok=True)
    (out/name).write_bytes(data)
    result={'system':'biomni','run_type':'historical-partial','file':name,'sha256':sha256(data).hexdigest(),
            'authentic_sequence_files_available':False,'matched_suite_input':False,
            'final_mutation_impact_report_available':False,'model_identity_available':False,
            'complete_token_usage_available':False,'included_in_live_comparison':False,
            'reported_recovery':'The supplied record reports an initial annotation-based Tol2 concern followed by sequence/orientation-based correction. This is historical source testimony, not independent validation of the missing construct.'}
    (out/'provenance.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
