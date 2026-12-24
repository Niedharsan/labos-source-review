"""Exact supplied PAM geometry only; no nuclease defaults, scoring or guide choice."""
import re
from .validation import dna, integer, topology as check_topology
from .primitives import _IUPAC_REGEX, reverse_complement, circular_slice, sha256_text


def map_crispr_pam(sequence, pam, guide_length, pam_side, cut_offset, topology, max_results=1000):
    dna(sequence);dna(pam,ambiguous=True,label='pam');check_topology(topology)
    integer(guide_length,'guide_length',1,1000)
    integer(cut_offset,'cut_offset',0,guide_length)
    integer(max_results,'max_results',1,10000)
    if pam_side not in ('5prime','3prime'):
        raise ValueError('pam_side must explicitly be 5prime or 3prime')
    n=len(sequence);width=guide_length+len(pam)
    regex=re.compile(''.join(_IUPAC_REGEX[b] for b in pam))
    rows=[];count=0
    def interval(start,end,strand):
        if strand=='-':start,end=n-end,n-start
        if topology=='circular':
            span=end-start;start%=n;end=start+span
        return {'start_0based':start,'end_unwrapped':end,'strand':strand,
                'wraps_origin':end>n}
    if width<=n:
        for strand,oriented in (('+',sequence),('-',reverse_complement(sequence))):
            for start in range(n if topology=='circular' else n-width+1):
                window=circular_slice(oriented,start,start+width,topology=topology)
                gs=start if pam_side=='3prime' else start+len(pam)
                ps=start+guide_length if pam_side=='3prime' else start
                pam_text=window[guide_length:] if pam_side=='3prime' else window[:len(pam)]
                if not regex.fullmatch(pam_text):continue
                count+=1
                if len(rows)>=max_results:continue
                cut=gs+cut_offset if strand=='+' else n-(gs+cut_offset)
                if topology=='circular':cut%=n
                rows.append({'protospacer':window[:guide_length] if pam_side=='3prime' else window[len(pam):],
                    'pam':pam_text,'protospacer_interval':interval(gs,gs+guide_length,strand),
                    'pam_interval':interval(ps,ps+len(pam),strand),
                    'supplied_cut_boundary_0based':cut})
    return {'candidates':rows,'total_matches':count,'truncated':count>max_results,
        'sequence_sha256':sha256_text(sequence),'topology':topology,
        'coordinate_system':'supplied top strand, 0-based half-open unwrapped intervals; cut is a boundary',
        'geometry':{'pam':pam,'pam_side':pam_side,'guide_length':guide_length,
                    'cut_offset_from_oriented_protospacer_start':cut_offset},
        'enumeration_order':'plus strand then minus strand, each in oriented source order',
        'selected_candidate':None,'limitations':'Exact local PAM mapping only. No activity score, genome-wide off-target evidence, nuclease inference or biological selection. Cut boundary uses the supplied offset; it is not an inferred cleavage mechanism.'}
