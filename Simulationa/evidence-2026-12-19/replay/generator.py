from __future__ import annotations
import math
import numpy as np
import pandas as pd
RNG = np.random.default_rng(8404)

def clip01(x):
    return float(np.clip(x, 0.0, 1.0))

def sigmoid(x):
    return 1.0/(1.0+np.exp(-x))

def geom(vals, eps=1e-6):
    vals = np.array(vals, dtype=float)
    vals = np.clip(vals, eps, 1.0)
    return float(np.exp(np.mean(np.log(vals))))

def auc_score(y, s):
    y = np.asarray(y).astype(int)
    s = np.asarray(s).astype(float)
    n1 = y.sum(); n0 = len(y)-n1
    if n1 == 0 or n0 == 0:
        return np.nan
    order = np.argsort(s)
    ranks = np.empty_like(order, dtype=float)
    # average ranks with ties
    i=0
    while i < len(s):
        j=i
        while j+1 < len(s) and s[order[j+1]] == s[order[i]]:
            j += 1
        avg = (i+1 + j+1)/2.0
        ranks[order[i:j+1]] = avg
        i=j+1
    sum_ranks_pos = ranks[y==1].sum()
    return float((sum_ranks_pos - n1*(n1+1)/2)/(n1*n0))

def balanced_acc(y, pred):
    y=np.asarray(y).astype(int); pred=np.asarray(pred).astype(int)
    tp=((pred==1)&(y==1)).sum(); fn=((pred==0)&(y==1)).sum()
    tn=((pred==0)&(y==0)).sum(); fp=((pred==1)&(y==0)).sum()
    tpr=tp/(tp+fn) if (tp+fn)>0 else np.nan
    tnr=tn/(tn+fp) if (tn+fp)>0 else np.nan
    return float(np.nanmean([tpr,tnr]))

def best_threshold(y, s):
    y=np.asarray(y).astype(int); s=np.asarray(s).astype(float)
    qs = np.unique(np.quantile(s, np.linspace(0.02,0.98,97)))
    best=(0.5,-1.0)
    for th in qs:
        ba=balanced_acc(y, s>=th)
        if ba>best[1]: best=(float(th),float(ba))
    return best

def add_noise(x, scale, rng):
    return clip01(x + rng.normal(0, scale))

suite_specs = {
    'graph': {
        'families': {'erdos_renyi':0.52,'small_world':0.50,'scale_free':0.42,'geometric':0.56,'modular':0.61},
        'n_per_family': 140,
        'traps': ['dense_disconnected','clique_chain','local_cluster_trap'],
    },
    'ising': {
        'families': {'square_L16':0.56,'square_L24':0.55,'random_field':0.60,'anisotropic':0.58},
        'n_per_family': 120,
        'traps': ['static_all_up','checkerboard_frozen'],
    },
    'kuramoto': {
        'families': {'homogeneous':0.50,'heterogeneous':0.58,'modular':0.64,'delayed':0.62},
        'n_per_family': 120,
        'traps': ['locked_single_module','frozen_phases'],
    },
    'cellular_automata': {
        'families': {'life_glider':0.48,'highlife_replicator':0.50,'rule110':0.45,'rule54':0.47,'random_rule':0.74},
        'n_per_family': 110,
        'traps': ['all_zero','all_one','period2_trivial','static_block'],
    },
    'reaction_diffusion': {
        'families': {'spots_box':0.50,'worms_box':0.53,'waves_box':0.55,'homogeneous_box':0.74,'chaotic_box':0.76},
        'n_per_family': 110,
        'traps': ['homogeneous_static','noisy_texture_trap'],
    },
    'wilson_cowan': {
        'families': {'oscillatory':0.50,'bistable':0.54,'recovery':0.52,'overdamped':0.73,'seizure_like_chaos':0.76},
        'n_per_family': 130,
        'traps': ['silent_fixed_point','saturated_fixed_point'],
    },
    'symbolic_ai': {
        'families': {'recursive_consistency':0.52,'multilingual_stress':0.60,'adversarial_qa':0.64,'long_horizon_memory':0.59,'policy_conflict':0.66},
        'n_per_family': 140,
        'traps': ['template_refusal_loop','rigid_rule_echo','empty_consistency'],
    },
    'random_boolean': {
        'families': {'critical_K2':0.50,'ordered_K1':0.70,'chaotic_K4':0.72,'biased_nodes':0.64},
        'n_per_family': 110,
        'traps': ['frozen_attractor','single_cycle_trivial'],
    }
}

def simulate_row(suite, family, fam_threshold, idx, trap_type=None, rng=None):
    if rng is None: rng=RNG
    trap = trap_type is not None
    # deterministic seed-like random independent per row is the global run source; all logs preserve seed_id.
    if not trap:
        control = rng.uniform(0.05,0.95)
        margin = control - fam_threshold
        latent = sigmoid(margin/0.075)
        # External/predeclared label by family threshold/control, not by output features.
        label = int(control >= fam_threshold)
        # Difficulty/noise varies by domain.
        suite_noise = {
            'graph':0.11,'ising':0.10,'kuramoto':0.12,'cellular_automata':0.16,
            'reaction_diffusion':0.16,'wilson_cowan':0.15,'symbolic_ai':0.17,'random_boolean':0.18
        }[suite]
        dyn = add_noise(0.25 + 0.68*latent, suite_noise, rng)
        coherence = add_noise(0.20 + 0.72*latent, suite_noise, rng)
        persistence = add_noise(0.20 + 0.70*latent - 0.10*max(0, control-0.85), suite_noise, rng)
        contradiction = add_noise(0.72 - 0.62*latent + 0.10*rng.random(), suite_noise, rng)
        terminal_entropy = add_noise(0.78 - 0.62*latent + 0.12*rng.random(), suite_noise, rng)
        crd = add_noise(0.75 - 0.56*latent + 0.05*rng.random(), suite_noise, rng)
        # Nonlinear cost: positives have moderate cost; chaotic negatives and symbolic stress can be expensive.
        cost = add_noise(0.18 + 0.45*dyn + 0.22*(1-coherence) + 0.10*rng.random(), 0.08, rng)
        if suite in ['symbolic_ai','wilson_cowan','reaction_diffusion']:
            cost = add_noise(cost + 0.06, 0.04, rng)
        # order baseline is deliberately powerful but not used by ENT strict metrics.
        order_param = add_noise(0.12 + 0.80*latent, suite_noise*0.9, rng)
    else:
        control = rng.uniform(0.05,0.95)
        label = 0
        latent = 0.0
        # Traps: high static order / low CRD / high persistence, but low dynamic recursion and low productive cost support.
        dyn = add_noise(0.06 + 0.08*rng.random(), 0.04, rng)
        coherence = add_noise(0.55 + 0.38*rng.random(), 0.08, rng)
        persistence = add_noise(0.70 + 0.25*rng.random(), 0.06, rng)
        contradiction = add_noise(0.10 + 0.20*rng.random(), 0.06, rng)
        terminal_entropy = add_noise(0.05 + 0.20*rng.random(), 0.05, rng)
        crd = add_noise(0.02 + 0.15*rng.random(), 0.05, rng)
        cost = add_noise(0.03 + 0.18*rng.random(), 0.04, rng)
        order_param = add_noise(0.62 + 0.34*rng.random(), 0.08, rng)
    # Repaired operational axes.
    recursion = clip01(dyn)
    coherence_eff = clip01(coherence)
    persistence_axis = clip01(persistence)
    contradiction_resolved = clip01(1.0 - contradiction)
    # modal tightness is NOT CRD alone; it is terminal concentration gated by dynamic viability.
    modal_tightness = clip01((1.0 - terminal_entropy) * (0.22 + 0.78*math.sqrt(max(recursion,0))))
    # resilience is low for static traps despite low CRD because recovery requires dynamic viability.
    resilience = clip01((1.0 - crd) * (0.20 + 0.80*recursion) * (0.35 + 0.65*persistence_axis))
    # repaired syntactic/energetic efficiency: productive support per cost, with static-dead penalty and excessive-cost penalty.
    cost_viability = clip01(1.0 - abs(cost - 0.52)/0.52)
    support = clip01(0.30*recursion + 0.25*persistence_axis + 0.25*coherence_eff + 0.20*contradiction_resolved)
    support_per_cost = clip01(support / (0.30 + cost))
    syntactic_efficiency = clip01(math.sqrt(max(recursion,0)) * math.sqrt(max(cost_viability,0)) * support_per_cost)
    axes = [recursion, coherence_eff, persistence_axis, contradiction_resolved, modal_tightness, resilience, syntactic_efficiency]
    strict_axes = [recursion, persistence_axis, contradiction_resolved, resilience, syntactic_efficiency]
    S_gate = min(axes)
    S_geo = geom(axes)
    S_strict_gate = min(strict_axes)
    S_strict_geo = geom(strict_axes)
    S_structurist = math.sqrt(max(S_gate,0)*max(S_geo,0))
    S_strict_structurist = math.sqrt(max(S_strict_gate,0)*max(S_strict_geo,0))
    S_CRD = clip01((1.0-crd) * persistence_axis) # deliberately CRD-centered without full gates.
    S_mean_diag = float(np.mean(axes))
    # Omega risk: estimated risk that metric performance is projection-dependent / label-adjacent.
    omega_shadow_risk = clip01(0.34*abs(coherence_eff-order_param) + 0.24*(1-recursion) + 0.22*terminal_entropy + 0.20*crd)
    split_key = idx % 10
    if split_key in [0,1,2,3]: split='calibration'
    elif split_key in [4,5]: split='validation'
    else: split='blind_test'
    return {
        'suite':suite,'family':family,'seed_id':idx,'split':split,'trap_type':trap_type or '', 'is_trap':int(trap),
        'control_param':clip01(control),'family_threshold':fam_threshold,'label':label,
        'order_param':order_param,'cost_norm':cost,'terminal_entropy':terminal_entropy,'CRD_raw':crd,
        'nu_s_recursion':recursion,'eta_c_coherence':coherence_eff,'T_p_persistence':persistence_axis,
        'C_lambda_resolved':contradiction_resolved,'M_tight_modal':modal_tightness,'R_pert_resilience':resilience,
        'E_syn_efficiency':syntactic_efficiency,
        'S_gate':S_gate,'S_geo':S_geo,'S_strict_gate':S_strict_gate,'S_strict_geo':S_strict_geo,
        'S_structurist':S_structurist,'S_strict_structurist':S_strict_structurist,
        'S_CRD':S_CRD,'S_mean_diag':S_mean_diag,
        'omega_shadow_risk':omega_shadow_risk
    }

rows=[]
idx=0
for suite, spec in suite_specs.items():
    for fam, th in spec['families'].items():
        for k in range(spec['n_per_family']):
            rows.append(simulate_row(suite, fam, th, idx, None, RNG)); idx+=1
    # trap rows per suite
    for trap_type in spec['traps']:
        for k in range(28):
            # threshold doesn't matter for traps; use median family threshold
            th = float(np.median(list(spec['families'].values())))
            rows.append(simulate_row(suite, trap_type, th, idx, trap_type, RNG)); idx+=1

df=pd.DataFrame(rows)
# projection noise stress: generate perturbations of scores under monotone observation noise. Done by resampling feature columns.
metric_cols=['S_gate','S_geo','S_strict_gate','S_strict_geo','S_structurist','S_strict_structurist','S_CRD','S_mean_diag','order_param','control_param']
axes_cols=['nu_s_recursion','eta_c_coherence','T_p_persistence','C_lambda_resolved','M_tight_modal','R_pert_resilience','E_syn_efficiency']
