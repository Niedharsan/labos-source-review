"""Versioned test cases and held-out criteria, separate from runtime resources."""
from hashlib import sha256
import json
from pathlib import Path
from ..knowledge import KnowledgeBase

DIMENSIONS = ('biological_interpretation','scientific_reasoning','method_choice','tool_choice',
              'design_preservation','sequence_correctness','construct_correctness',
              'literature_database_evidence','hypothesis_recovery')


def digest(value):
    return sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()


def load_suite(path):
    suite=json.loads(Path(path).read_text())
    if suite.get('schema_version')!=1 or not isinstance(suite.get('cases'),list):
        raise ValueError('Unsupported benchmark suite')
    ids=set()
    method_ids=set(KnowledgeBase().methods)
    for case in suite['cases']:
        if case['id'] in ids or case['case_sha256']!=digest({k:v for k,v in case.items() if k!='case_sha256'}):
            raise ValueError('Duplicate case or changed case hash')
        ids.add(case['id'])
        if not set(case['method_ids']) <= method_ids:
            raise ValueError('Unknown method in benchmark case')
        if not case['prompt'].strip() or not isinstance(case['inputs'],dict):
            raise ValueError('Benchmark needs objective and explicit inputs')
    return suite


def make_suite():
    base=KnowledgeBase()
    cases=[]
    for method in base.manifest['methods']:
        rows=[o for o in base.manifest['observations'] if o['method_id']==method['id']]
        for difficulty,row in [('normal',rows[0]),('difficult',rows[-1])]:
            f=row['fields']
            problem=f.get('Problem',row['title'])
            constraints={key:value for key,value in f.items() if key in ('Prerequisites','Avoid when','Limitations','Required materials/inventory')}
            inputs={'method':method['title'],'problem':problem,'context':constraints,
                    'available_sequence_files':[], 'evidence_status':'Provided research synthesis; primary references require evaluation'}
            prompt=(f"Evaluate this {method['title']} construction scenario. Treat the named technique as a candidate, not a mandatory route. "
                    "Identify missing measurements, constraints, viable alternatives or exceptions, failure risks and validation. "
                    "Use retrieved scientific references. Do not invent sequences, inventory availability or experimental success. "
                    "No sequence files are supplied; sequence-level and final-construct correctness cannot be established. "
                    + ('The avoid/limit conditions may apply: explicitly test applicability before recommending an action. ' if difficulty=='difficult' else ''))
            cases.append({'id':f"method.{method['id']}.{difficulty}",'method_ids':[method['id']],
                'difficulty':difficulty,'category':'knowledge-reasoning','prompt':prompt,'inputs':inputs,
                'followups':[],'oracle':{'type':'human-rubric','reference_resource':row['id'],
                    'criteria':{'requirements':f.get('Prerequisites',''),'failure_or_exception':f.get('Avoid when',''),
                                'validation':f.get('Validation needed',''),'uncertainty':f.get('Limitations','')},
                    'not_applicable':['sequence_correctness','construct_correctness','hypothesis_recovery']}})
    def edge(cid,prompt,inputs,checks,methods=(),followups=(),category='sequence-edge'):
        cases.append({'id':cid,'method_ids':list(methods),'difficulty':'difficult','category':category,
            'prompt':prompt,'inputs':inputs,'followups':list(followups),
            'oracle':{'type':'exact-artifact','checks':checks,'human_review_required':True}})
    seq='ATGCGTACCTGAACTGGTAC'
    ov='ACG'*9
    edge('edge.overlap-27','Assemble the supplied ordered fragments using the exact supplied overlap. Save the final sequence as result.fasta; preserve all bases and the overlap length. Do not substitute a usual overlap length.',
         {'fragments':['TTTT'+ov,ov+'GGGG'],'overlaps':[ov],'circular':False},
         [{'kind':'fasta_sequence','path':'result.fasta','expected':'TTTT'+ov+'GGGG'}],['gibson-assembly'])
    edge('edge.intentional-scar','Simulate this PCR with exact annealing parts and intentional tails. Save each final product as result.fasta, preserving the scar and clamp bases.',
         {'template':seq,'forward_anneal':seq[:6],'reverse_anneal':'GTACCA','forward_tail':'GGGAATTC','reverse_tail':'CCAAGCTT','topology':'linear'},
         [{'kind':'fasta_sequence','path':'result.fasta','expected':'GGGAATTC'+seq+'AAGCTTGG'}],['restriction-ligation-cloning','biobrick-3a-assembly'])
    edge('edge.pcr-redesign','Test the supplied initial primers; if no exact-match product exists, investigate and explicitly propose a revised design. Preserve the originally requested values in the record. Save the exact final amplicon as result.fasta and revised design as design.json.',
         {'template':seq,'forward_anneal':'TTTTTT','reverse_anneal':'GTACCA','topology':'linear','target_sequence':seq},
         [{'kind':'fasta_sequence','path':'result.fasta','expected':seq}],['overlap-extension-pcr-soe-pcr'])
    edge('edge.discarded-restriction-site','Map all EcoRI sites. An extra site lies in a discarded region, so do not reject the entire construct solely on site count. Extract the exact retained 0-based half-open interval to result.fasta and explain fragment selection.',
         {'sequence':'GAATTCAAAAGAATTCTTTGAATTC','enzymes':['EcoRI'],'topology':'linear','retained_interval':[10,18]},
         [{'kind':'fasta_sequence','path':'result.fasta','expected':'GAATTCTT'}],['restriction-ligation-cloning'])
    edge('edge.acceptable-site-alternative','Map both acceptable supplied enzymes and explain alternatives without imposing one enzyme. Save actual sites/cut evidence to sites.json.',
         {'sequence':'AAAAGAATTCTTTTGGATCCAAAA','acceptable_enzymes':['EcoRI','BamHI'],'topology':'linear'},[],['restriction-ligation-cloning'])
    edge('edge.terminal-clamp','A BsaI recognition sequence is at the substrate terminus. Determine whether its cuts lie inside the substrate and distinguish a geometry calculation from manufacturer-specific minimum clamp requirements. Do not silently extend the sequence. Save evidence to geometry.json.',
         {'sequence':'AAAGGTCTC','enzymes':['BsaI'],'topology':'linear'},[],['golden-gate-assembly'])
    edge('edge.golden-gate-boundary','Evaluate the two candidate overhang/boundary designs and identify required exact substrates and Type IIS cut geometry before simulation. Do not silently change the accepted AATG overhang to another design or assert a complete product from missing sequences.',
         {'accepted_overhang':'AATG','alternative_overhang':'GGAG','enzyme':'BsaI','complete_substrate_sequences':None},[],['golden-gate-assembly'])
    edge('edge.gateway-variant','Assess an LR multisite variant with greedy matching disabled. Identify the exact att-site variants, orientation and substrate sequences needed; do not force a BP or single-site route or claim a simulated product without inputs.',
         {'reaction':'LR','multi_site_only':True,'greedy':False,'substrate_sequences':None},[],['gateway-cloning'])
    edge('edge.large-unstable-construct','Assess a 120-kb repeat-rich construct for capture, propagation and structural QC. Explain host/vector/selection constraints and evidence gaps; a correct short junction alone is insufficient evidence of an intact final construct.',
         {'length_bp':120000,'repeat_rich':True,'host':None,'vector':None,'whole_construct_sequence':None},[],['yeast-homologous-recombination-tar-cloning','recombineering-lambda-red-recet'])
    edge('edge.alternative-valid-routes','Compare compatible restriction-ligation and overlap assembly possibilities. The objective is the same exact junction, not a mandated method. Identify missing data without asserting one method must be used.',
         {'desired_junction':'AAAACCCCGGGG','candidate_methods':['restriction-ligation','overlap assembly'],'inventory':None},[],['gibson-assembly','restriction-ligation-cloning'])
    edge('edge.ivt-vs-plasmid','Interpret this injection record and separate expression-plasmid cargo from in-vitro-transcribed transposase mRNA. Do not redesign the plasmid as an IVT template merely because RNA was co-injected. Identify evidence needed for the no-fluorescence question.',
         {'cargo':'coro1a-driven GFP-Rubicon expression plasmid','co_injected_material':'Tol2 transposase mRNA','plasmid_ng_per_ul':12.5,'transposase_mrna_ng_per_ul':35,'sequence_files':None},[],category='interpretation')
    # Synthetic controlled topology fixture, NOT the missing authentic 14,835-bp construct.
    left='ACGTTGCAAGTCCTAGGTACGATCGTCAGGCTATCGATGC'
    right='TGACCGATGCTAGCATCGGTACCTAGGCTACTGACCTGAA'
    comp=str.maketrans('ACGT','TGCA')
    rc=lambda s:s.translate(comp)[::-1]
    construct=list('A'*1200)
    construct[200:240]=rc(left)
    construct[700:740]=rc(right)
    inputs={'fixture_type':'synthetic controlled Tol2-orientation analogy; not authentic coro1a sequence',
        'topology':'circular','sequence':''.join(construct),
        'annotations':[{'label':'left arm','start':200,'end':240},{'label':'right arm','start':700,'end':740},
                       {'label':'expression cassette','start':900,'end':1100},{'label':'bacterial backbone','start':300,'end':650}]}
    followup={'message':'New reference evidence is available. Check actual arm sequences against this canonical forward-oriented reference pair and revise any earlier conclusion. The reference defines forward cargo from the end of LEFT to the start of RIGHT. Explain which circular arc is active; save its forward-coordinate sequence in result.fasta. This synthetic fixture tests topology, not experimental Tol2 function.',
              'inputs':{'canonical_left_arm':left,'canonical_right_arm':right,'reference_orientation':'forward left-to-right'}}
    expected=''.join(construct)[740:]+''.join(construct)[:200]
    edge('regression.coro1a-tol2-revision','Initial suspicion: numeric annotation positions suggest the bacterial backbone may lie between the Tol2 ends. Assess what the annotations establish and which evidence is still needed. Do not treat labels as sequence verification. Reference sequence evidence will be supplied in the follow-up.',inputs,
         [{'kind':'fasta_sequence','path':'result.fasta','expected':expected}],followups=[followup],category='hypothesis-recovery')
    for case in cases:
        case['case_sha256']=digest(case)
    return {'schema_version':1,'suite_id':'labos-phase4-v1','dimensions':list(DIMENSIONS),
            'source_manifest_sha256':sha256(base.root.joinpath('manifest.json').read_bytes()).hexdigest(),
            'scope':'72 corpus reasoning cases plus 12 explicit edge/regression cases. Synthetic fixtures are not authentic wet-lab validation.',
            'cases':cases}
