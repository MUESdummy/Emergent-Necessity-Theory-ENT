from necessity_app.data import build_internal_catalog, get_domain_threshold, list_domain_thresholds


def test_threshold_lookup():
    threshold = get_domain_threshold("qaoa")
    assert threshold.tau_p == 1.5
    assert threshold.kappa_r == 1.32


def test_list_thresholds_contains_expected_domains():
    domains = set(list_domain_thresholds().keys())
    assert {"qaoa", "eeg_recovery", "llm_symbolic_drift", "string_vacua_stability"}.issubset(domains)


def test_catalog_points_to_existing_repo_assets():
    catalog = build_internal_catalog()
    assert catalog["simulation_methods"]
    assert any(path.endswith("Simulationa/Neural_validation.py") for path in catalog["simulation_methods"])
