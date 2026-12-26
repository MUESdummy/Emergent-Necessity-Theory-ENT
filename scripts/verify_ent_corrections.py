"""Meaningful documentary and mathematical checks for the 2026-12-16 documentary update.

Python 3.12 / NumPy 2.3.5 is the recorded reproduction environment.
These checks do not validate ENT empirically or repair legacy executables.
"""
import hashlib
from copy import deepcopy
import json
import math
import platform
import re
import subprocess
import sys
from fractions import Fraction
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import numpy as np

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from Simulationa.quantum_history import historical_bytes

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / 'ent-claims.json').read_text())
checks = []

def passed(name, evidence):
    checks.append({'checkpoint': len(checks)+1, 'name': name, 'status': 'pass', 'evidence': evidence})

for source in D['protected_source_files']:
    assert hashlib.sha256(historical_bytes(ROOT, source['path'])).hexdigest() == source['sha256'], source['path']
passed('Historical source bytes preserved', f'{len(D["protected_source_files"])} PDF, DOCX, scientific/script and prior correction files match baseline hashes.')

assert len(D['papers']) == 35
assert sum(len(p['paths']) for p in D['papers']) == 37
assert sum(p['physical_pages'] for p in D['papers']) == 230
for p in D['papers']:
    assert p['pages_read'] == list(range(1,p['physical_pages']+1))
    for path in p['paths']:
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == p['sha256']
passed('Corpus manifest completeness', '35 unique PDFs, 37 paths, 230 recorded physical pages; manifest and source files agree. Reading is a recorded human/AI review activity, not inferred from hashes.')

finding_ids = [f['finding_id'] for f in D['findings']]
paper_ids = [p['paper_id'] for p in D['papers']]
claim_ids = [c['claim_id'] for c in D['numerical_claims']['claims']]
claim_by_id = {c['claim_id']: c for c in D['numerical_claims']['claims']}
assert len(set(finding_ids)) == len(finding_ids)
assert len(set(claim_ids)) == len(claim_ids)
for f in D['findings']:
    assert f['classification'] in D['classification_definitions']
    assert f['basis'] and f['current_annotation'] and f['locations']
    for l in f['locations']:
        if 'paper_id' in l:
            assert l['paper_id'] in paper_ids
for p in D['papers']:
    assert set(p['finding_ids']) <= set(finding_ids)
    assert set(p['numerical_claim_ids']) <= set(claim_ids)
passed('Source and finding references resolve', f'{len(finding_ids)} source-specific findings and {len(claim_ids)} numerical entries have unique IDs and valid references.')

assert D['summary']['universal_quantum_tau_c']['value'] is None
assert D['summary']['physical_SUSY_energy_TeV']['value'] is None
assert D['summary']['reproduced_vacuum_expression']['units'] == 'dimensionless'
assert 'not established' in D['summary']['null_meaning']
passed('Unestablished quantities remain explicit', 'No universal quantum cutoff or physical SUSY energy is silently substituted; null means not established, not a numeric value.')

np.random.seed(42)
x = np.abs(np.random.normal(1.0,0.3,10000))
y = np.abs(np.random.normal(0.5,0.2,10000))
tau = x / np.sqrt(y)
selected = tau >= 1.8
v = float(np.exp(1.8-np.median(tau[~selected])))
assert int(selected.sum()) == 2642
assert math.isclose(v,1.719832528507609,rel_tol=1e-12)
assert math.isclose(float(tau.mean()),1.5757735924677574,rel_tol=1e-12)
assert math.isclose(float(tau.std(ddof=0)),1.0390926875770037,rel_tol=1e-12)
skew = float(np.mean((tau-tau.mean())**3)/tau.std(ddof=0)**3)
assert math.isclose(skew,9.22302040811604,rel_tol=1e-12)
alternative = float(np.exp(1.8-np.median(tau)))
percent = float(selected.mean()*100)
assert math.isclose(D['summary']['reproduced_vacuum_expression']['value'],v,rel_tol=1e-12), 'Summary disagrees with reproduced expression'
for claim_id, calculated in [('ENT-SYN-001',v),('ENT-SYN-002',alternative),('ENT-VAC-001',percent)]:
    assert math.isclose(claim_by_id[claim_id]['audit_reproduced_value'],calculated,rel_tol=1e-12), claim_id+' disagrees with its reproduction'
archived_reproduction=json.loads((ROOT/'docs/data/ENT_Numerical_Reproduction_2026-12-13.json').read_text())
for key,calculated in [('published_formula_output_dimensionless',v),('alternative_whole_median_output_dimensionless',alternative),('selected_percent',percent)]:
    assert math.isclose(archived_reproduction[key],calculated,rel_tol=1e-12), key+' disagrees with archived reproduction'
passed('Published synthetic vacuum arithmetic', {'selected':2642,'N':10000,'percent':26.42,'below_subset_median':float(np.median(tau[~selected])),'dimensionless_output':v,'alternative_whole_sample_output_not_source_estimator':alternative,'finite_sample_mean':float(tau.mean()),'finite_sample_SD_ddof0':float(tau.std()),'biased_moment_skewness':skew,'register_consistency':'Calculated results match the published summary, ENT-SYN-001, ENT-SYN-002, ENT-VAC-001 and archived reproduction record.'})

z = np.diag([1.,-1.]); eye = np.eye(2)
h = -np.kron(np.kron(z,z),eye)-np.kron(np.kron(eye,z),z)
eig = np.linalg.eigvalsh(h)
assert eig.tolist() == [-2.,-2.,0.,0.,0.,0.,2.,2.]
assert h[3,3] == h[6,6] == 0
assert -h[0,0] == 2
assert math.isclose(1.982/2*100,99.1)
assert claim_by_id['ENT-Q-003']['derived_replacement_value'] == float(-eig.min())
assert math.isclose(claim_by_id['ENT-Q-005']['audit_derived_value'],math.log(2),rel_tol=1e-12)
assert archived_reproduction['H_eigenvalues'] == eig.tolist()
assert archived_reproduction['objective_maximum'] == float(-eig.min())
passed('Hamiltonian and claimed-state consistency', {'spectrum':eig.tolist(),'maximum_objective':2,'objective_on_reported_011_110_support':0,'percentage_1_982_of_2':99.1,'interpretation':'Exact finite-matrix arithmetic; no optimizer run, hardware execution or entanglement certification.'})

gpt = Fraction(800,100)*Fraction(1,10)*Fraction(1,100)
mues = Fraction(500,100)*Fraction(9,10)*3
assert gpt == Fraction(1,125) and mues == Fraction(27,2)
passed('STSR table arithmetic', {'GPT4_from_printed_inputs':float(gpt),'MUES_from_printed_inputs':float(mues),'scope':'Recomputed from the printed inputs. The claimed empirical anchors have unverified provenance.'})

grid=np.linspace(0,10,1000); sigma=1.5
gauss=np.exp(-(grid-5)**2/(2*sigma**2))
analytic=(1/sigma**2-(grid-5)**2/sigma**4)*gauss*2
numerical=-np.gradient(np.gradient(2*gauss,grid),grid)
err=np.abs(numerical-analytic)
assert math.isclose(float(err.max()),.017060088702602654,rel_tol=1e-8)
assert math.isclose(float(err[2:-2].max()),3.9583027010903216e-5,rel_tol=1e-8)
passed('Gaussian derivative and boundary convention', {'analytical_trough_locations':[5-math.sqrt(3)*sigma,5+math.sqrt(3)*sigma],'whole_grid_max_error':float(err.max()),'max_error_excluding_two_points_per_end':float(err[2:-2].max()),'scope':'Prescribed mathematical profile, not a measured gravity estimate.'})

original=Fraction(2,2); scaled=Fraction(4,3)
assert original != scaled
R=np.array([3.,2.]); C=np.ones(2); k=R/C; H=np.cumsum(R-C); stress=(k-1)**2*H
assert stress.tolist() == [8.,3.] and min(k)>=2
assert math.isclose(1.6+.5*.4,1.8)
passed('Counterexamples to overbroad mathematical claims', {'fixed_epsilon_scaling':{'original':'1','actual_scaled':'4/3','claimed_scaled':'1'},'TCH':{'kappa':k.tolist(),'H':H.tolist(),'stress':stress.tolist()},'CCH':{'alpha':1,'kappa_function':'kappa(tau)=tau','abs_entropy_modulation':1,'tau_dot':.5,'time_from_1_6_to_1_8':.4},'scope':'Counterexamples to stated unrestricted claims; no silently repaired dynamics.'})

rho=np.full((2,2),.5)
elementwise=float(-np.trace(rho @ np.log(rho)))
e=np.linalg.eigvalsh(rho); spectral=float(-np.sum(e[e>0]*np.log(e[e>0])))
assert math.isclose(elementwise,2*math.log(2)) and spectral == 0
passed('Quantum entropy expression and endpoint identity', {'source_elementwise_log_expression':elementwise,'spectral_pure_state_entropy':spectral,'terminal_ratio_identity':'tau_last/tau_last=1 whenever tau_last is finite and nonzero; not independent threshold estimation.'})

generated=['simulations.html','archive-guide.html','corrections.html','paper-status.html','docs/ENT_Public_Corrections_2026-12-13.md','docs/ENT_Paper_Status_2026-12-13.md']
generated.append('docs/integrity-2026-12-16/axioms.md')
before={n:(ROOT/n).read_bytes() for n in generated}
subprocess.run([sys.executable,str(ROOT/'scripts/build_ent_corrections.py')],check=True)
assert all((ROOT/n).read_bytes()==v for n,v in before.items())
passed('Generated human and machine views agree', 'The checked registers regenerate all seven committed human-readable views without a byte difference.')

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='th': assert a.get('scope') in ['col','row','colgroup','rowgroup'], 'Table headers need an explicit scope'
        if 'id' in a: self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])

htmls={n:Links() for n in ['index.html','corrections.html','paper-status.html','simulations.html','archive-guide.html']}
for n,p in htmls.items():
    p.feed((ROOT/n).read_text());assert len(set(p.ids))==len(p.ids),n
for n,p in htmls.items():
    for link in p.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        rel=unquote(u.path)
        target=(ROOT/rel) if rel else ROOT/n
        if rel in ['./','/']:target=ROOT/'index.html'
        assert target.exists(),(n,link)
        if u.fragment and target.name in htmls:
            assert u.fragment in htmls[target.name].ids,(n,link)
release_files=generated+['Consciousness_Structure_Calibration/README.md','docs/README.md','archive-links.json','Simulationa/README.md','Simulationa/results.json','Simulationa/check_results.py','ent-claims.json','docs/ENT_Correction_Method_2026-12-13.md']
A = ROOT / 'docs/integrity-2026-12-16'
release_files += [str(item.relative_to(ROOT)) for item in A.rglob('*') if item.suffix in ('.md','.py','.csv','.json')]
for n in release_files:
    t=(ROOT/n).read_text()
    assert not re.search(r'libfile_|/workspace/|[?&]token=|turn\d+(?:search|view)',t),n
passed('Public links, anchors and privacy boundary', 'All local links/anchors resolve and table headers have explicit scope attributes. Generated release files contain no private file IDs, scratch paths, signed token URLs or tool citation IDs.')

K = D['current_manuscript']
Q = D['quantum_integrity_pause']
C = D['axiom_continuity']
assert K['designation']=='K84' and K['version']=='4.8'
assert K['url']=='https://doi.org/10.5281/zenodo.17517075'
assert K['sha256']==next(p['sha256'] for p in D['papers'] if p['paper_id']==K['paper_id'])
assert K['sha256']=='81a1b752601077e8e1c978e8549e32300c877cf67524a7d496ba09b04447cd88'
assert {v['url'].split('/')[-1] for v in K['earlier_reading']}=={'15939045','16409084'}
for fname, parsed in htmls.items():
    text=(ROOT/fname).read_text()
    assert K['url'] in parsed.links
    for old in K['earlier_reading']:
        assert old['is_current_manuscript'] is False
        assert '<del><a href="'+old['url']+'"' in text
        assert '~~[' in (ROOT/'README.md').read_text().split(old['url'])[0].splitlines()[-1]
    if fname in ['simulations.html','archive-guide.html']:
        assert 'corrections.html#quantum-integrity-pause' in parsed.links
    elif fname!='index.html':
        assert {'quantum-integrity-pause','axiom-continuity'} <= set(parsed.ids)
        assert C['details'] in parsed.links and Q['review_url'] in parsed.links
assert all(f['status_date'] in ['2026-12-13','2026-12-16'] for f in D['findings'])
passed('Current and historical records', 'K84 identity and SHA-256 match. Both earlier links retained and struck through. Notice anchors and dated records present.')

fields=['claim_id', 'quantity', 'source_reported_values', 'units', 'source_role', 'definition', 'sources']
projection=[{k:x.get(k) for k in fields} for x in D['numerical_claims']['claims']]
assert hashlib.sha256(json.dumps(projection,sort_keys=True).encode()).hexdigest()=='516f0bd496b492d32fff93a6e0cbdfd3ecc14f52ae2f565f8d994009eb2b8545'
assert Q['status']=='active' and Q['evidence_eligible'] is False and Q['expires'] is None
assert Q['replacement_cutoff'] is None and Q['current_calibrated_quantum_cutoff'] is None
qids={c for c in claim_ids if c.startswith('ENT-Q-')} | {'ENT-PUB-003'}
assert len(qids)==8 and set(Q['directly_annotated_claim_ids'])==qids
for qid in qids:
    c=claim_by_id[qid]
    assert c['empirical_use']=='integrity_pause' and c['eligible_for_empirical_confirmation'] is False
    assert c['integrity_notice']==Q['public_notice']
assert C['historical_cutoffs_changed'] is False and C['universal_claim_confirmed'] is False
assert [x['id'] for x in C['axioms']]==['K84-A1','K84-A2','K84-A3','K84-A4']
assert len(C['source_commitments'])==3
passed('Historical values and failure rules', '24 original entries match the archived projection of names, values, units, roles, definitions and source IDs. Eight quantum entries carry the pause. Four K84 hypotheses and failure-rule comparison remain explicit.')

lo,hi=Fraction(1,10),Fraction(18,10)
assert (lo+hi)/2==Fraction(95,100)<1
assert (lo**2+hi**2)/2==Fraction(1625,1000)>1
assert Fraction(99,50)==Fraction(132,100)*Fraction(3,2)
assert (Fraction(99,50)-Fraction(3,2))/(2-Fraction(3,2))==Fraction(96,100)
assert int(np.argmax(np.array([False, False]))) == 0
assert Fraction(17,8)/(Fraction(2**2,4)+Fraction(1,16))==Fraction(5,8)/(Fraction(1,4)+Fraction(1,16))==2
assert Fraction(17,8)>2 and Fraction(5,8)<1
passed('Decision and instrument counterexamples', 'Quadratic re-expression preserves both instantaneous decisions and flips the mean gate. Conditional ratio bound, empty crossing mask and equal-score oscillator pair checked.')

def read(name):
    return json.loads((A/name).read_text())
def sha(name):
    return hashlib.sha256((A/name).read_bytes()).hexdigest()
matrix=read('falsifiers/falsifier_matrix.json')
assert len({x['claim_id'] for x in matrix['records']})==len(matrix['records'])==15
assert matrix['source_sha256']==sha('falsifiers/'+matrix['source_appendix'])
osc=read('falsifiers/results/oscillator_result.json')
assert osc['csv_sha256']==sha('falsifiers/results/oscillator_cases.csv')
assert osc['script_sha256']==sha('falsifiers/oscillator_check.py')
assert osc['rows']==992 and osc['minimum_errors_increasing_scalar_threshold']==80
assert osc['minimum_errors_any_deterministic_scalar_classifier']==12
for item in read('quantum/quantum_sources.json')['files']:
    assert hashlib.sha256(historical_bytes(ROOT, item['file'])).hexdigest()==item['sha256']
for item in read('recover/ENT_Run_Recovery_2026-12-16.json')['source_files']:
    b=(ROOT/item['name']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+bytes(1)+b).hexdigest()==item['git_sha1']
quantum=read('quantum/quantum_results.json')
assert quantum['new_observations']==0 and quantum['historical_optimizer_recovered'] is False
cross=next(e for e in quantum['circuit']['selected_angles'] if abs(e['q']-1.5)<1e-10)
assert abs(cross['contrast']-49/64)<1e-12 and abs(cross['dephased_contrast'])<1e-12
assert abs(cross['q']-cross['dephased_q'])<1e-12
out=ROOT/'docs/data/ENT_Correction_Verification_2026-12-16.json'
for md in A.rglob('*.md'):
    for u in re.findall(r'\]\(([^)]+)\)',md.read_text()):
        if not urlsplit(u).scheme and not u.startswith('#'):
            dest=(md.parent/unquote(urlsplit(u).path)).resolve()
            assert dest==out or dest.exists(),(md,u)
review = D['mathematical_review']
n_prior = review['preserved_finding_count']
assert n_prior == 143 and len(D['findings']) >= n_prior + 2
# WEB-012's Cambridge link moved. Check today's destination, then reconstruct only
# that historical pointer on a copy before applying the original 143-finding digest.
prior = deepcopy(D['findings'][:n_prior])
archived = D['reference_updates']['WEB-012']['archived_reference']
sources = next(row for row in prior if row['finding_id'] == 'WEB-012')['external_primary_sources']
assert sources[0] == 'https://www.cam.ac.uk/research/news/the-human-brain-is-on-the-edge-of-chaos'
sources[0] = archived['origin'] + archived['superseded_path']
frozen = json.dumps(prior, ensure_ascii=False, sort_keys=True).encode()
assert hashlib.sha256(frozen).hexdigest() == '39a7498adbdf33409f79a8cb9db30a2a578a5201932899e1dac2db3f04b97774' == review['prior_findings_sha256']
assert {'FORMAL-K84-09','FORMAL-K84-10'} <= set(finding_ids)
for page in ['corrections.html', 'paper-status.html']:
    assert 'mathematical-review' in htmls[page].ids
    assert all(item['id'] in htmls[page].ids for item in review['items'])
ratio = (ROOT / 'docs/ENT_Paper_Status_2026-12-13.md').read_text().split('### FORMAL-UNITY-01 ', 1)[1].split('### ', 1)[0]
assert ratio.index('N₁D₂ = N₂D₁') < ratio.index('**Basis:**')
assert review['new_physical_bound'] is None and review['physical_energy_TeV'] is None
output = subprocess.check_output([sys.executable, str(A/'mathematical_checks.py')], text=True)
results = json.loads(output)
assert results['detector_bound'] is None and results['vacuum']['energy_TeV'] is None
assert results['stsr_finite_rows'][-2:] == [0.008,13.5]
assert results['vacuum']['selected'] == 2642
rows = {item['id']:item for item in review['items']}
assert abs(results['vacuum']['population_fraction'] - rows['ENT-MATH-05']['population']['selection_probability_approx']) < 1e-12
assert abs(results['gravity_numerical_quotient'] / rows['ENT-MATH-01']['grid_quotient_unmapped'] - 1) < 1e-10
sim = json.loads((ROOT/'Simulationa/results.json').read_text())
arc = json.loads((ROOT/'archive-links.json').read_text())
assert len(sim['records']) == 8 and len(sim['related']) == 8
assert {p['paper_id'] for p in sim['paper_index']} == set(paper_ids)
assert sim['derived_energy_TeV'] is None and sim['changes_to_historical_thresholds'] is False
assert sim['independent_empirical_validation'] is False and sim['quantum_status'] == 'integrity_pause'
assert 'version-check' in htmls['archive-guide.html'].ids
assert arc['version_check'] == D['version_check']
for key, field in [('reading_copy_doi','doi'),('reading_copy_url','url'),('sha256','sha256'),('version','version')]:
    assert arc['version_check'][key] == K[field]
assert len(arc['entries']) == arc['entry_count'] == 19
assert arc['project_reading_copy'] == K['url'] == sim['current_reading']
for item in arc['entries']:
    assert item['id'] in htmls['archive-guide.html'].ids
    assert item['archive_url'] in htmls['archive-guide.html'].links
    assert set(item['related_paper_ids']) <= set(paper_ids)
for item in sim['records']+sim['related']:
    assert item['id'] in htmls['simulations.html'].ids
for name,page in htmls.items():
    for link in page.links:
        u=urlsplit(link)
        if u.hostname=='emergent-necessity.org' and u.fragment and u.path[1:] in htmls:
            assert u.fragment in htmls[u.path[1:]].ids,(name,link)
subprocess.run([sys.executable,str(ROOT/'Simulationa/check_results.py')],check=True,stdout=subprocess.PIPE)
passed('Appendix evidence consistency', '15 test cases, source and output hashes, local Markdown links and archived diagnostics checked. All 143 earlier findings preserved. Eight additional mathematical checks, two new K84 findings and the amended ratio comparison verified. Rechecked 43 simulation and paper paths, 10 numerical groups and 19 archive guides. Rerun the two SciPy scripts separately for earlier numerical experiments.')
assert len(checks)==16
result={'release_id':D['release_id'],'assessment_date':D['assessment_date'],'environment':{'python':platform.python_version(),'numpy':np.__version__},'checkpoints':checks,'limitations':['These 16 checkpoints verify this documentary correction and the explicitly identified mathematics; they do not certify all ENT principles.','The legacy repository Python workflow already failed at the baseline Quantum_validation.py syntax error; no historical executable or workflow is silently repaired or disabled.','Independent empirical calibration and external peer review remain separate tasks.']}
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'pass','checkpoints':len(checks),'environment':result['environment'],'report':str(out.relative_to(ROOT))}))
