import copy
import io
import struct
import tempfile
import unittest
from pathlib import Path
from Bio import SeqIO
from Bio.Restriction import EcoRI, BsaI
from Bio.Seq import Seq
from labos.resources import Catalog, Resource
from labos.toolbox import molecular as m, sequence as s
from labos.toolbox.workspace import Workspace
from labos.toolbox.registry import resources
from labos.toolbox.primitives import reverse_complement as rc


class ScienceTests(unittest.TestCase):
    def test_invalid_sequence_and_coordinates_never_cleaned_or_clipped(self):
        for seq in ('acgt', 'AC GT', 'ACGT!', ''):
            with self.assertRaises(ValueError):
                s.analyze_sequence(seq, 'linear')
        for start, end in ((-1, 5), (0, 7), (4, 2), (0, 0.5)):
            with self.assertRaises(ValueError):
                s.extract_sequence('AACCGG', start, end, 'linear', '+')
        with self.assertRaises(ValueError):
            s.analyze_sequence('ACGT', 'Circular')

    def test_circular_coordinates_and_strand_identity(self):
        self.assertEqual(s.extract_sequence('AACCGG', 4, 8, 'circular', '+')['sequence'], 'GGAA')
        self.assertEqual(s.extract_sequence('AACCGG', -2, 2, 'circular', '-')['sequence'], 'TTCC')
        self.assertTrue(s.compare_sequences('CCGGAA', 'AACCGG', 'circular', False)['same_molecule'])
        self.assertTrue(s.compare_sequences(rc('AAACCG'), 'AAACCG', 'circular', True)['same_molecule'])
        self.assertFalse(s.compare_sequences(rc('AAACCG'), 'AAACCG', 'circular', False)['same_molecule'])

    def test_motifs_at_origin_and_ambiguous_substrates(self):
        r = s.find_motif('ATTCAAAAGA', 'GAATTC', 'circular', True)
        self.assertEqual(r['definite_hits'][0]['recognition_start_0based'], 8)
        self.assertTrue(r['definite_hits'][0]['wraps_origin'])
        ambiguous = s.find_motif('GAANTC', 'GAATTC', 'linear', True)
        self.assertEqual(ambiguous['definite_hits'], [])
        self.assertEqual(len(ambiguous['potential_unresolved_hits']), 1)

    def test_restriction_map_matches_independent_biopython_search(self):
        for seq, enzyme in (('AAAAGAATTCTTTTGAATTCAAA', EcoRI), ('AAAGGTCTCACAGTAAAGAGACCTTT', BsaI)):
            sites = m.restriction_map(seq, [str(enzyme)], 'linear')['enzymes'][0]['sites']
            self.assertEqual(sorted(h['top_cut_0based'] + 1 for h in sites), sorted(enzyme.search(Seq(seq))))
        site = m.restriction_map('AAAAGAATTCTTTT', ['EcoRI'], 'linear')['enzymes'][0]['sites'][0]
        self.assertEqual((site['top_cut_0based'], site['bottom_cut_0based'], site['overhang_sequence']), (5, 9, 'AATT'))

    def test_outside_cuts_reported_not_clipped(self):
        hit = m.restriction_map('AAAGGTCTC', ['BsaI'], 'linear')['enzymes'][0]['sites'][0]
        self.assertFalse(hit['cut_within_substrate'])
        self.assertEqual(hit['top_cut_0based'], 10)
        self.assertIsNone(hit['overhang_sequence'])

    def test_extra_restriction_sites_all_remain_visible(self):
        mapped = m.restriction_map('GAATTCAAAAGAATTCTTTGAATTC', ['EcoRI'], 'linear')
        self.assertEqual(len(mapped['enzymes'][0]['sites']), 3)
        with self.assertRaisesRegex(ValueError, 'Unknown exact'):
            m.restriction_map('ACGT', ['ecori'], 'linear')

    def test_digest_duplex_end_geometry_and_exact_ligation(self):
        result = m.digest('AAAAGAATTCTTTT', ['EcoRI'], 'linear')
        self.assertTrue(result['cut_occurred'])
        self.assertEqual(len(result['fragments']), 2)
        molecules = [{k: f[k] for k in ('watson', 'crick', 'ovhg')} for f in result['fragments']]
        ligated = m.ligate(molecules, False, False, False, 20)
        products = [r['duplex_span_sequence'] for r in ligated['products']]
        self.assertIn('AAAAGAATTCTTTT', products)
        self.assertIsNone(ligated['selected_product'])
        with self.assertRaisesRegex(ValueError, 'not complementary'):
            m.duplex_record({'watson': 'AAAA', 'crick': 'CCCC', 'ovhg': 0})

    def test_no_cut_returns_unchanged_and_circular_digest_is_linearized(self):
        uncut = m.digest('AACCGG', ['EcoRI'], 'circular')
        self.assertFalse(uncut['cut_occurred'])
        self.assertEqual(uncut['fragments'][0]['duplex_span_sequence'], 'AACCGG')
        cut = m.digest('ATTCAAAAGA', ['EcoRI'], 'circular')
        self.assertEqual(len(cut['fragments']), 1)
        self.assertFalse(cut['fragments'][0]['circular'])

    def test_overlap_length_27_preserved_and_mismatch_not_repaired(self):
        overlap = 'ACG' * 9
        result = m.overlap_assembly(['TTTT' + overlap, overlap + 'GGGG'], [overlap], False)
        self.assertEqual(result['sequence'], 'TTTT' + overlap + 'GGGG')
        self.assertEqual(result['junctions'][0]['overlap_length_bp'], 27)
        with self.assertRaisesRegex(ValueError, 'not resized'):
            m.overlap_assembly(['AAAACCCC', 'CCCGGGG'], ['CCCC'], False)

    def test_oligo_three_fragment_and_circular_overlap_assembly(self):
        self.assertEqual(m.overlap_assembly(['AAAACCCC', 'CCCCGGGG', 'GGGGTTTT'], ['CCCC', 'GGGG'], False)['sequence'], 'AAAACCCCGGGGTTTT')
        r = m.overlap_assembly(['AAAACCCC', 'CCCCGGGGAAAA'], ['CCCC', 'AAAA'], True)
        self.assertEqual(r['sequence'], 'AAAACCCCGGGG')
        self.assertEqual(r['topology'], 'circular')

    def test_pcr_tails_clamps_and_exact_annealing_preserved(self):
        template = 'ATGCGTACCTGAACTGGTAC'
        f, rev = template[:6], rc(template[-6:])
        result = m.simulate_pcr(template, f, rev, 'GGGAATTC', 'CCAAGCTT', 'linear', 20)
        self.assertEqual(result['products'][0]['sequence'], 'GGGAATTC' + template + rc('CCAAGCTT'))
        self.assertEqual(result['forward_primer'], 'GGGAATTC' + f)
        self.assertEqual(result['reverse_primer'], 'CCAAGCTT' + rev)
        self.assertEqual(m.simulate_pcr(template, 'TTTTTT', rev, '', '', 'linear', 20)['products'], [])

    def test_primer_added_sites_clamps_and_junctions_remain_scientist_owned(self):
        template='ATGCGTACCTGAACTGGTAC'
        forward_tail='TACGGAATTCAC'
        reverse_tail='CGTAAAGCTTGG'
        result=m.simulate_pcr(template,template[:6],rc(template[-6:]),forward_tail,reverse_tail,'linear',20)
        product=result['products'][0]['sequence']
        self.assertEqual(result['forward_primer'],forward_tail+template[:6])
        self.assertEqual(result['reverse_primer'],reverse_tail+rc(template[-6:]))
        self.assertEqual(product,forward_tail+template+rc(reverse_tail))
        sites=m.restriction_map(product,['EcoRI','HindIII'],'linear')
        self.assertTrue(sites)
        root=Path(__file__).resolve().parents[1]/'src/labos/knowledge/data'
        wording='A required site does not have to pre-exist in an insert. When biologically acceptable, choose a PCR boundary and design the recognition site, terminal clamp bases, and any required junction/frame-restoration bases. Validate the resulting primer-tail geometry and exact PCR/restriction product.'
        for file in ['skills/restriction-ligation-cloning/SKILL.md','reports/method_restriction-ligation-cloning_practical_reasoning.md']:
            text=(root/file).read_text()
            self.assertIn(wording,text)
        from labos.runtime import SYSTEM
        self.assertIn('tools validate exact supplied sequences and must not silently overwrite them.',SYSTEM)

    def test_global_primer_guidance_covers_freely_selectable_regions_across_methods(self):
        from labos.runtime import SYSTEM
        self.assertIn('Design freely selectable primer sequence in the context of the complete primer, preserving the intended molecular design while avoiding unnecessary sequence features that compromise primer quality. Validate the complete primer and revise freely selectable regions when needed.',SYSTEM)
        for kind in ['Gibson/HiFi overlaps','Golden Gate tails','mutagenesis','knock-in','sequencing primers']:
            self.assertIn(kind,SYSTEM)
        self.assertIn('Primer revisions are scientist decisions',SYSTEM)

    def test_pcr_circular_origin_and_ambiguous_sites_not_selected(self):
        template = 'AAAACCCCGGGGTTTT'
        result = m.simulate_pcr(template, 'GGGG', rc('AAAA'), '', '', 'circular', 20)
        self.assertEqual(result['products'][0]['sequence'], 'GGGGTTTTAAAA')
        self.assertEqual(result['products'][0]['template_end_unwrapped'], 20)
        multiple = m.simulate_pcr('AAAACCCCAAAACCCC', 'AAAA', 'GGGG', '', '', 'linear', 20)
        self.assertEqual(len(multiple['products']), 3)

    def test_translation_frame_code_and_terminal_bases(self):
        r = s.translate('ATGAAATAAG', 0, '+', 1)
        self.assertEqual(r['protein'], 'MK*')
        self.assertEqual(r['untranslated_terminal_bases'], 'G')
        self.assertEqual(s.translate('TGA', 0, '+', 2)['protein'], 'W')
        self.assertEqual(s.translate(rc('ATGAAATAA'), 0, '-', 1)['protein'], 'MK*')
        orfs = s.scan_orfs('CCCATGAAATAACCC', 1, 2, ['ATG'], ['TAA','TAG','TGA'], 'linear')['orfs']
        self.assertEqual(orfs[0]['coding_sequence'], 'ATGAAATAA')

    def test_alignment_reports_indel_and_exact_scoring(self):
        r = s.align_sequences('ACGTACGT', 'ACGACGT', 'global', 2, -1, -3, -0.5, 3)
        self.assertIn('-', r['alignments'][0]['query_aligned'])
        self.assertEqual(r['scoring']['gap_open'], -3)
        self.assertEqual(r['alignments'][0]['target_aligned'].replace('-', ''), 'ACGTACGT')
        self.assertEqual(r['alignments'][0]['query_aligned'].replace('-', ''), 'ACGACGT')

    def test_genbank_roundtrip_preserves_wrapping_feature_and_topology(self):
        features = [{'label': 'cross-origin', 'type': 'misc_feature', 'start': 8, 'end': 14, 'strand': '-'}]
        r = s.export_sequence('AAAACCCCGGGG', 'genbank', 'construct', 'circular', features)
        parsed = s.parse_document(r['content'], 'genbank')['records'][0]
        self.assertEqual(parsed['sequence'], 'AAAACCCCGGGG')
        self.assertEqual(parsed['topology'], 'circular')
        self.assertEqual(len(parsed['features'][0]['parts']), 2)
        native = SeqIO.read(io.StringIO(r['content']), 'genbank')
        self.assertEqual(str(native.features[0].extract(native.seq)), rc('GGGGAA'))
        with self.assertRaisesRegex(ValueError, 'cannot preserve features'):
            s.export_sequence('AAAACCCCGGGG', 'fasta', 'construct', 'circular', features)

    def test_snapgene_binary_file_and_fasta_parsing(self):
        with tempfile.TemporaryDirectory() as d:
            w = Workspace(d)
            # Minimal authentic SnapGene packet framing (cookie + DNA packet).
            cookie = b'SnapGene' + struct.pack('>HHH', 1, 1, 1)
            seq = b'ACGTACGT'
            data = b'\x09' + struct.pack('>I', len(cookie)) + cookie + b'\x00' + struct.pack('>I', len(seq)+1) + b'\x01' + seq
            Path(d, 'input.dna').write_bytes(data)
            parsed = w.parse_sequence_file('input.dna', 'snapgene')
            self.assertEqual(parsed['records'][0]['sequence'], 'ACGTACGT')
            self.assertEqual(parsed['records'][0]['topology'], 'circular')
            w.write('input.fa', '>one\nACGT\n')
            self.assertEqual(w.parse_sequence_file('input.fa', 'fasta')['records'][0]['id'], 'one')

    def test_primer_thermodynamics_uses_supplied_conditions(self):
        r = m.primer_thermodynamics('ACGTGCGTACGTTAGCTAGC', 'GCTAGCTAACGTACGCACGT', 50, 1.5, 0.2, 250, 37)
        self.assertGreater(r['tm_celsius'], 0)
        self.assertEqual(r['conditions']['dna_conc'], 250)
        self.assertIn('heterodimer', r['structures'])

    def test_restriction_ligation_product_alternatives_not_selected(self):
        molecules = [{'sequence': 'CCCGAATTCAAAGAATTCCCC', 'circular': True},
                     {'sequence': 'GGGAATTCAGGTGAATTCGG', 'circular': False}]
        result = m.restriction_ligation(molecules, ['EcoRI'], False, True, 20)
        self.assertGreaterEqual(len(result['products']), 2)
        self.assertIsNone(result['selected_product'])
        sequences = [r['duplex_span_sequence'] for r in result['products']]
        self.assertTrue(any('AGGT' in x for x in sequences))
        self.assertTrue(any('ACCT' in x for x in sequences))

    def test_golden_gate_retains_supplied_overhangs_and_reports_remaining_sites(self):
        molecules = [{'sequence':'AAAAGGTCTCACAGTAAAAAATTGCTGAGACCAAAA','circular':False},
                     {'sequence':'AAAAGGTCTCATTGCCCCCCCCAGTTGAGACCAAAA','circular':False}]
        original = copy.deepcopy(molecules)
        result = m.golden_gate(molecules,['BsaI'],True,20)
        self.assertEqual(molecules,original)
        self.assertEqual(result['products'][0]['duplex_span_sequence'],'CAGTAAAAAATTGCCCCCCC')
        self.assertEqual(result['post_assembly_restriction_maps'][0]['enzymes'][0]['sites'],[])
        self.assertIsNone(result['selected_product'])
        with self.assertRaises(ValueError):
            m.golden_gate(molecules,['EcoRI'],True,20)

    def test_gateway_native_lr_recombination_and_exact_source_inputs(self):
        attL = 'CAAATAATGATTTTATTTTGACTGATAGTGACCTGTTCGTTGCAACAAATTGATAAGCAATGCTTTCTTATAATGCCAACTTTGTACAAAAAAGCAGGCT'
        attR = 'ACAACTTTGTACAAAAAAGCTGAACGAGAAACGTAAAATGATATAAATATCAATATATTAAATTAGATTTTGCATAAAAAACAGACTACATAATACTGTAAAACACAACATATGCAGTCACTATG'
        molecules = [{'sequence': 'AAA' + attL + 'CCC', 'circular': False}, {'sequence': 'GGG' + attR + 'TTT', 'circular': False}]
        original = copy.deepcopy(molecules)
        result = m.gateway(molecules, 'LR', False, False, False, 20)
        self.assertEqual(molecules, original)
        self.assertEqual(len(result['products']), 2)
        self.assertIsNone(result['selected_product'])
        with self.assertRaises(ValueError):
            m.gateway(molecules, 'lr', False, False, False, 20)

    def test_catalog_validates_without_coercion_and_detects_mutation(self):
        def mutate(design):
            design['overlap'] = 25
            return 'changed'
        args = {'design': {'overlap': 27}}
        catalog = Catalog([Resource('bad', 'tool', 'test', handler=mutate)])
        with self.assertRaisesRegex(ValueError, 'mutated'):
            catalog.execute('bad', args)
        self.assertEqual(args['design']['overlap'], 27)
        with tempfile.TemporaryDirectory() as d:
            c = Catalog(resources(d))
            self.assertGreaterEqual(len(c.resources), 30)
            self.assertIn('overlap_assembly', [r.id for r in c.retrieve('Gibson')])
            with self.assertRaises(Exception):
                c.execute('extract_sequence', {'sequence':'ACGT', 'start':'0', 'end':4, 'topology':'linear', 'strand':'+'})
