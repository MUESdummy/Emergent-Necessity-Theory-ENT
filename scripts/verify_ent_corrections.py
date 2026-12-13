"""Meaningful documentary and mathematical checks for the 2026-12-13 correction.

Python 3.12 / NumPy 2.3.5 is the recorded reproduction environment.
These checks do not validate ENT empirically or repair legacy executables.
"""
import hashlib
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

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / 'ent-claims.json').read_text())
checks = []

def passed(name, evidence):
    checks.append({'checkpoint': len(checks)+1, 'name': name, 'status': 'pass', 'evidence': evidence})

for source in D['protected_source_files']:
    assert hashlib.sha256((ROOT / source['path']).read_bytes()).hexdigest() == source['sha256'], source['path']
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
passed('STSR table arithmetic', {'GPT4_from_printed_inputs':float(gpt),'MUES_from_printed_inputs':float(mues),'scope':'Illustrative calculations only, not measured performance or consciousness.'})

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

generated=['corrections.html','paper-status.html','docs/ENT_Public_Corrections_2026-12-13.md','docs/ENT_Paper_Status_2026-12-13.md']
before={n:(ROOT/n).read_bytes() for n in generated}
subprocess.run([sys.executable,str(ROOT/'scripts/build_ent_corrections.py')],check=True)
assert all((ROOT/n).read_bytes()==v for n,v in before.items())
passed('Generated human and machine views agree', 'The same register regenerates all four committed human-readable views without a byte difference.')

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='th': assert a.get('scope') in ['col','row','colgroup','rowgroup'], 'Table headers need an explicit scope'
        if 'id' in a: self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])

htmls={n:Links() for n in ['index.html','corrections.html','paper-status.html']}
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
release_files=generated+['ent-claims.json','docs/ENT_Correction_Method_2026-12-13.md']
for n in release_files:
    t=(ROOT/n).read_text()
    assert not re.search(r'libfile_|/workspace/|[?&]token=|turn\d+(?:search|view)',t),n
passed('Public links, anchors and privacy boundary', 'All local links/anchors resolve and table headers have explicit scope attributes. Generated release files contain no private file IDs, scratch paths, signed token URLs or tool citation IDs.')

result={'release_id':D['release_id'],'assessment_date':D['assessment_date'],'environment':{'python':platform.python_version(),'numpy':np.__version__},'checkpoints':checks,'limitations':['These 12 checkpoints verify this documentary correction and the explicitly identified mathematics; they do not certify all ENT principles.','The legacy repository Python workflow already failed at the baseline Quantum_validation.py syntax error; no historical executable or workflow is silently repaired or disabled.','Independent empirical calibration and external peer review remain separate tasks.']}
out=ROOT/'docs/data/ENT_Correction_Verification_2026-12-13.json'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'pass','checkpoints':len(checks),'environment':result['environment'],'report':str(out.relative_to(ROOT))}))
