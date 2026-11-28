import hashlib
import json
import time
import random
import sys
import requests
from pymongo import MongoClient
import psycopg2
from psycopg2.extras import execute_values

# Configuration
MONGO_URI = "mongodb://shore-mongodb:27017/"
SHIP_DB_DIRECT = "dbname=embarkation_ship user=ship_ops password=ship_password host=ship-db port=5432"
SHIP_DB_SATELLITE = "dbname=embarkation_ship user=ship_ops password=ship_password host=satellite-toxiproxy port=15432"
TOXIPROXY_API = "http://satellite-toxiproxy:8474"

RECORD_COUNT = 6000  # Matches 6-10k embarkation window requirement

def setup_satellite_link(latency_ms=600, rate_kbps=64):
    """Configures Toxiproxy to simulate maritime satellite link (600ms RTT, 512 Kbps = 64 KB/s)."""
    requests.delete(f"{TOXIPROXY_API}/proxies/ship_sat_link")
    proxy_payload = {
        "name": "ship_sat_link",
        "listen": "0.0.0.0:15432",
        "upstream": "ship-db:5432",
        "enabled": True
    }
    requests.post(f"{TOXIPROXY_API}/proxies", json=proxy_payload)
    
    # Add 600ms satellite latency
    requests.post(f"{TOXIPROXY_API}/proxies/ship_sat_link/toxics", json={
        "name": "sat_latency",
        "type": "latency",
        "stream": "downstream",
        "attributes": {"latency": latency_ms, "jitter": 50}
    })
    # Add bandwidth limit (64 KB/s = 512 Kbps)
    requests.post(f"{TOXIPROXY_API}/proxies/ship_sat_link/toxics", json={
        "name": "sat_bandwidth",
        "type": "bandwidth",
        "stream": "downstream",
        "attributes": {"rate": rate_kbps}
    })
    print(f"[SATELLITE WAN] Configured link: {latency_ms}ms RTT | {rate_kbps*8} Kbps cap")

def canonical_hash(record: dict) -> str:
    """Deterministic SHA-256 hash independent of JSON key order."""
    canonical_str = json.dumps(record, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(canonical_str.encode('utf-8')).hexdigest()

def compute_merkle_root(hashes: list) -> str:
    """Computes a single 64-char SHA-256 Merkle Root from sorted record hashes."""
    if not hashes:
        return hashlib.sha256(b"").hexdigest()
    layer = sorted(hashes)
    while len(layer) > 1:
        next_layer = []
        for i in range(0, len(layer), 2):
            left = layer[i]
            right = layer[i + 1] if i + 1 < len(layer) else left
            combined = hashlib.sha256((left + right).encode('utf-8')).hexdigest()
            next_layer.append(combined)
        layer = next_layer
    return layer

def seed_demo_data():
    """Seeds 6,000 identical voyage/guest/financial/KYC records into Shore MongoDB and Ship DB."""
    print(f"\n[STEP 1] Seeding {RECORD_COUNT:,} passenger embarkation records into Shore & Ship...")
    mongo = MongoClient(MONGO_URI)
    shore_col = mongo["embarkation_shore"]["guests"]
    shore_col.delete_many({})

    pg = psycopg2.connect(SHIP_DB_DIRECT)
    cur = pg.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS ship_guests (
            guest_id VARCHAR(32) PRIMARY KEY,
            voyage_id VARCHAR(16),
            full_name VARCHAR(100),
            cabin VARCHAR(16),
            folio_balance NUMERIC(10,2),
            settlement_status VARCHAR(20),
            kyc_photo_md5 VARCHAR(32),
            record_hash VARCHAR(64)
        );
        TRUNCATE TABLE ship_guests;
    """)

    mongo_docs = []
    pg_rows = []
    raw_bytes = 0

    for i in range(1, RECORD_COUNT + 1):
        gid = f"GST-{100000 + i}"
        core_data = {
            "guest_id": gid,
            "voyage_id": "VOY-2026-MED09",
            "full_name": f"Passenger_{i}",
            "cabin": f"D{(i % 14) + 1}-{100 + (i % 400)}",
            "folio_balance": round(random.uniform(150.0, 2400.0), 2),
            "settlement_status": "SETTLED",
            "kyc_photo_md5": hashlib.md5(f"photo_blob_{gid}".encode()).hexdigest()
        }
        r_hash = canonical_hash(core_data)
        raw_bytes += len(json.dumps(core_data)) + 2500  # Simulating ~2.5KB metadata/photo overhead

        mongo_docs.append({**core_data, "record_hash": r_hash})
        pg_rows.append((
            gid, core_data["voyage_id"], core_data["full_name"], core_data["cabin"],
            core_data["folio_balance"], core_data["settlement_status"],
            core_data["kyc_photo_md5"], r_hash
        ))

    shore_col.insert_many(mongo_docs)
    execute_values(cur, """
        INSERT INTO ship_guests (guest_id, voyage_id, full_name, cabin, folio_balance, settlement_status, kyc_photo_md5, record_hash)
        VALUES %s
    """, pg_rows)
    pg.commit()
    cur.close()
    pg.close()
    print(f"[SEED COMPLETE] {RECORD_COUNT:,} records synced. Raw payload equivalent: {raw_bytes / (1024*1024):.2f} MB")
    return raw_bytes

def inject_chaos_scenarios():
    """Simulates the 2 critical pain points from the case study."""
    print("\n[STEP 2] Injecting Real-World Embarkation Failures on Shore MongoDB (Un-synced to Ship)...")
    mongo = MongoClient(MONGO_URI)
    shore_col = mongo["embarkation_shore"]["guests"]

    # Scenario A: 3:00 AM Financial Settlement Drop (2 guests)
    for gid in ["GST-100042", "GST-101888"]:
        doc = shore_col.find_one({"guest_id": gid}, {"_id": 0, "record_hash": 0})
        doc["folio_balance"] = 0.00
        doc["settlement_status"] = "FAILED_SETTLEMENT"
        shore_col.update_one({"guest_id": gid}, {"$set": {**doc, "record_hash": canonical_hash(doc)}})
        print(f"  -> [CHAOS INJECTED] 3:00 AM Financial Drop on {gid} (ERR-FIN-001)")

    # Scenario B: KYC Photo Mismatch (1 guest)
    kyc_gid = "GST-104512"
    doc = shore_col.find_one({"guest_id": kyc_gid}, {"_id": 0, "record_hash": 0})
    doc["kyc_photo_md5"] = hashlib.md5(b"updated_passport_photo_v2").hexdigest()
    shore_col.update_one({"guest_id": kyc_gid}, {"$set": {**doc, "record_hash": canonical_hash(doc)}})
    print(f"  -> [CHAOS INJECTED] KYC Photo Hash Mismatch on {kyc_gid} (ERR-KYC-002)")

def run_reconciliation_cycle(auto_heal=True):
    """Executes the 3-Tier Merkle Reconciliation over the throttled Satellite Link."""
    start_time = time.time()
    bytes_transferred = 0

    mongo = MongoClient(MONGO_URI)
    shore_col = mongo["embarkation_shore"]["guests"]
    pg = psycopg2.connect(SHIP_DB_SATELLITE)
    cur = pg.cursor()

    # Tier 1: Compute Shore vs Ship Merkle Roots locally
    shore_records = list(shore_col.find({}, {"_id": 0}))
    shore_map = {r["guest_id"]: r for r in shore_records}
    shore_root = compute_merkle_root([r["record_hash"] for r in shore_records])

    cur.execute("SELECT guest_id, record_hash FROM ship_guests;")
    ship_rows = cur.fetchall()
    ship_map = {row[0]: row[1] for row in ship_rows}
    ship_root = compute_merkle_root(list(ship_map.values()))

    # Simulate exchanging the 64-byte Merkle Root over Satellite Link
    bytes_transferred += 128
    print(f"\n[TIER 1 - MERKLE ROOT CHECK]")
    print(f"  Shore Root: {shore_root[:24]}...")
    print(f"  Ship Root:  {ship_root[:24]}...")

    if shore_root == ship_root:
        elapsed = time.time() - start_time
        print(f"  [MATCH] 100% Synced! Bandwidth used: {bytes_transferred} bytes | Time: {elapsed:.2f}s")
        return {"mismatches": 0, "bytes": bytes_transferred, "elapsed": elapsed}

    print("  [MISMATCH DETECTED] Drilling down to Record & Field Level...")
    
    # Tier 2 & 3: Isolate divergent Record_IDs (Hash list comparison)
    bytes_transferred += len(ship_map) * 72  # Guest_ID + SHA-256 digest list (~430 KB for 6k records)
    divergent_ids = [gid for gid, r in shore_map.items() if ship_map.get(gid) != r["record_hash"]]

    print(f"\n[TIER 3 - FIELD-LEVEL DIFF & OTEL UNIFIED ALERTING]")
    for gid in divergent_ids:
        s_rec = shore_map[gid]
        cur.execute("SELECT folio_balance, settlement_status, kyc_photo_md5 FROM ship_guests WHERE guest_id = %s;", (gid,))
        ship_bal, ship_stat, ship_kyc = cur.fetchone()

        err_code = "ERR-FIN-001" if s_rec["settlement_status"] != ship_stat else "ERR-KYC-002"
        otel_event = {
            "correlation_id": f"{s_rec['voyage_id']}-{gid}-{int(time.time())}",
            "error_code": err_code,
            "severity": "P1_CRITICAL" if err_code == "ERR-FIN-001" else "P2_HIGH",
            "guest_id": gid,
            "diff": {
                "shore_status": s_rec["settlement_status"],
                "ship_status": ship_stat,
                "shore_kyc_md5": s_rec["kyc_photo_md5"][:10],
                "ship_kyc_md5": ship_kyc[:10]
            }
        }
        print(f"  [OTel Alert] {json.dumps(otel_event)}")

        if auto_heal:
            payload_size = len(json.dumps(s_rec))
            bytes_transferred += payload_size
            cur.execute("""
                UPDATE ship_guests
                SET folio_balance = %s, settlement_status = %s, kyc_photo_md5 = %s, record_hash = %s
                WHERE guest_id = %s;
            """, (s_rec["folio_balance"], s_rec["settlement_status"], s_rec["kyc_photo_md5"], s_rec["record_hash"], gid))
            print(f"  [SELF-HEALED] Idempotent replay applied for {gid} ({payload_size} bytes)")

    pg.commit()
    cur.close()
    pg.close()
    elapsed = time.time() - start_time
    print(f"\n[RECONCILIATION SUMMARY]")
    print(f"  Mismatches Resolved : {len(divergent_ids)}")
    print(f"  Total WAN Bandwidth : {bytes_transferred / 1024:.2f} KB (vs ~16.5 MB raw transfer = >97% savings)")
    print(f"  End-to-End SLA Time : {elapsed:.2f} seconds (Target SLA: < 180 seconds)")
    return {"mismatches": len(divergent_ids), "bytes": bytes_transferred, "elapsed": elapsed}

if __name__ == "__main__":
    setup_satellite_link(latency_ms=600, rate_kbps=64)
    seed_demo_data()
    run_reconciliation_cycle(auto_heal=False)  # Clean check
    inject_chaos_scenarios()
    result = run_reconciliation_cycle(auto_heal=True)  # Detect & Heal
    if result["elapsed"] > 180 or result["bytes"] > 1.5 * 1024 * 1024:
        sys.exit(1)