from sync_engine import canonical_hash, compute_merkle_root, setup_satellite_link, seed_demo_data, inject_chaos_scenarios, run_reconciliation_cycle

def test_deterministic_hashing():
    rec_a = {"guest_id": "GST-1", "balance": 100.50, "cabin": "A1"}
    rec_b = {"cabin": "A1", "guest_id": "GST-1", "balance": 100.50}
    assert canonical_hash(rec_a) == canonical_hash(rec_b)

def test_merkle_root_sensitivity():
    h1 = canonical_hash({"id": 1, "val": "A"})
    h2 = canonical_hash({"id": 2, "val": "B"})
    h2_modified = canonical_hash({"id": 2, "val": "C"})
    assert compute_merkle_root([h1, h2]) != compute_merkle_root([h1, h2_modified])

def test_satellite_chaos_3min_sla():
    setup_satellite_link(latency_ms=600, rate_kbps=64)
    seed_demo_data()
    inject_chaos_scenarios()
    metrics = run_reconciliation_cycle(auto_heal=True)
    assert metrics["mismatches"] == 3
    assert metrics["elapsed"] < 180.0, f"SLA Breached: {metrics['elapsed']}s"
    assert metrics["bytes"] < 1.5 * 1024 * 1024, f"Bandwidth Ceiling Breached: {metrics['bytes']} bytes"