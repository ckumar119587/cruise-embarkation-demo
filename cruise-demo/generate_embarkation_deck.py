from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Initialize Widescreen 16:9 Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Brand Color Palette (Maritime Navy, Ocean Teal, Slate, Coral Accent)
NAVY = RGBColor(15, 39, 68)
TEAL = RGBColor(0, 128, 128)
LIGHT_BG = RGBColor(244, 247, 250)
WHITE = RGBColor(255, 255, 255)
DARK_TEXT = RGBColor(33, 37, 41)
MUTED_TEXT = RGBColor(100, 110, 125)
ACCENT = RGBColor(230, 81, 0)

def add_header(slide, title_text, category_text="EMBARKATION MODERNIZATION PROPOSAL"):
    # Background fill
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_BG

    # Top Navy Banner
    banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
    banner.fill.solid()
    banner.fill.fore_color.rgb = NAVY
    banner.line.fill.background()

    # Teal Accent Bar
    accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = TEAL
    accent_bar.line.fill.background()

    # Category Kicker
    cat_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.18), Inches(12), Inches(0.3))
    tf_cat = cat_box.text_frame
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category_text
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = RGBColor(120, 210, 210)

    # Slide Title
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.45), Inches(12.1), Inches(0.6))
    tf_title = title_box.text_frame
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(24)
    p_title.font.bold = True
    p_title.font.color.rgb = WHITE

def add_footer(slide, page_num):
    footer_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.3))
    tf = footer_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"Confidential — Cruise Line Solutions Architecture Proposal   |   Slide {page_num}"
    p.font.size = Pt(10)
    p.font.color.rgb = MUTED_TEXT
    p.alignment = PP_ALIGN.RIGHT

def add_bullets(slide, left, top, width, height, items, font_size=15):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for idx, (bold_prefix, text) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        run_b = p.add_run()
        run_b.text = f"▪ {bold_prefix}: " if bold_prefix else "▪ "
        run_b.font.bold = True
        run_b.font.size = Pt(font_size)
        run_b.font.color.rgb = NAVY

        run_t = p.add_run()
        run_t.text = text
        run_t.font.size = Pt(font_size)
        run_t.font.color.rgb = DARK_TEXT

def add_styled_table(slide, left, top, width, height, headers, rows, font_size=12):
    table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table

    # Header Row
    for col_idx, h_text in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = Pt(font_size + 1)
        p.font.color.rgb = WHITE

    # Data Rows
    for row_idx, row_data in enumerate(rows):
        bg_color = WHITE if row_idx % 2 == 0 else RGBColor(235, 241, 246)
        for col_idx, val in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_color
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(font_size)
            p.font.bold = (col_idx == 0)
            p.font.color.rgb = NAVY if col_idx == 0 else DARK_TEXT

# ==============================================================================
# SLIDE 1: Title & Executive Summary
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
add_header(s1, "From Reactive Firefighting to 3-Minute Proactive Assurance", "EXECUTIVE SUMMARY")
add_bullets(s1, 0.7, 1.45, 11.9, 5.2, [
    ("Current Pain Points", "Manual 4-hour Python scripts, siloed monitoring (Grafana, Splunk, Couchbase), and high-latency satellite links cause gangway delays and critical financial settlement failures."),
    ("Target Architecture", "Decentralized, edge-computed Cryptographic Hash & Merkle-Tree Reconciliation Engine paired with an OpenTelemetry (OTel) Unified Observability Pipeline."),
    ("98% Faster Detection", "Reduces reconciliation SLA from 4 hours down to < 3 minutes per tumbling window."),
    ("99% Bandwidth Reduction", "Exchanges lightweight SHA-256 digests (~1.5 MB) instead of raw payloads (~20 MB+ deltas / 5 GB full DB)."),
    ("Zero Gangway Surprises", "Catches 2 AM – 5 AM financial settlement and KYC photo mismatches hours before passengers arrive at the terminal.")
], font_size=16)
add_footer(s1, 1)

# ==============================================================================
# SLIDE 2: Business Value & KPI Scorecard
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Measuring Success: Business Value & Executive KPI Scorecard", "ROI & PERFORMANCE METRICS")
add_styled_table(s2, 0.6, 1.45, 12.1, 4.3,
    ["Value Pillar", "Core KPI Metric", "Measurement Source", "Current Baseline", "Post-MVP Target"],
    [
        ["Cost Reduction", "Manual Ops & Script Labor", "Ops timesheets & PagerDuty logs", "~4 hrs / voyage", "< 10 mins / voyage (-95%)"],
        ["Cost Reduction", "Sync Satellite Bandwidth", "WAN accelerator / MQTT telemetry", "~20 MB / 5-min delta", "< 1.5 MB / 5-min (-92%)"],
        ["Customer Sat (CSAT)", "Gangway Exception Rate", "Terminal scanner & Guest Services", "High Day-1 queue spikes", "-80% gangway diversions"],
        ["Customer Sat (CSAT)", "Embarkation Day-1 NPS", "Mobile app post-boarding survey", "Baseline fleet average", "+10 to +15 pt lift"],
        ["Revenue Protection", "Settlement Sync Leakage", "Financial ledger & audit logs", "~2 major failures / yr", "Zero un-synced settlements"],
        ["Revenue Growth", "Day-1 Onboard Spend Velocity", "Shipboard POS (first 6 hours)", "Baseline per-pax spend", "+3% to +5% Day-1 spend"]
    ], font_size=12)
add_bullets(s2, 0.6, 5.95, 12.1, 1.0, [
    ("Measurement Cadence", "Weeks 1–2 Baseline Capture -> Weeks 7–8 Shadow Mode Validation -> Days 30/60/90 Executive Fleet Comparison.")
], font_size=13)
add_footer(s2, 2)

# ==============================================================================
# SLIDE 3: Low-Bandwidth Edge Reconciliation Design
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Bandwidth-Optimized Edge Reconciliation Architecture", "SOLUTION ARCHITECTURE — DATA SYNC")
add_bullets(s3, 0.7, 1.45, 11.9, 5.3, [
    ("Edge-Computed State Hashing", "Shore and Ship compute deterministic SHA-256 hashes locally and transmit only compact metadata digests across the satellite link."),
    ("Structured Data (Voyage, Guest, Financial)", "Normalized into canonical JSON, sorted by key, and hashed at both the field-group and record levels."),
    ("KYC Photos (Binary Blobs)", "Never transmitted for validation. Both sides compute binary MD5/SHA-256 + byte-size on write, comparing only 64-byte strings."),
    ("Tier 1 — Merkle Root Check (Every 3 Mins)", "Exchange a single ~1 KB root hash per 5-minute window. If roots match, zero additional network traffic occurs."),
    ("Tier 2 & 3 — Bucket & Record Drill-Down", "On mismatch, isolate divergent bucket and exchange exact Record_ID + Field_Hash_Map (~50–200 KB), triggering targeted auto-replay.")
], font_size=15)
add_footer(s3, 3)

# ==============================================================================
# SLIDE 4: Architecture Flow Diagram Placeholder
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "End-to-End Shore-to-Ship Merkle Sync & Telemetry Flow", "SYSTEM DIAGRAM")
# Left Box: Shore
shore_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(3.8), Inches(4.8))
shore_box.fill.solid()
shore_box.fill.fore_color.rgb = WHITE
shore_box.line.color.rgb = NAVY
tf_sh = shore_box.text_frame
tf_sh.word_wrap = True
p = tf_sh.paragraphs[0]
p.text = "SHORE DATACENTER (Source of Truth)\n\n"
p.font.bold = True
p.font.size = Pt(15)
p.font.color.rgb = NAVY
p2 = tf_sh.add_paragraph()
p2.text = "1. MongoDB Oplog Change Streams\n2. Go/Rust CDC Hash Worker\n3. Canonical JSON -> SHA-256\n4. Shore Merkle Coordinator\n5. Central OTel Collector"
p2.font.size = Pt(13)
p2.font.color.rgb = DARK_TEXT

# Center Box: Satellite WAN
sat_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(2.2), Inches(3.7), Inches(3.4))
sat_box.fill.solid()
sat_box.fill.fore_color.rgb = RGBColor(225, 242, 245)
sat_box.line.color.rgb = TEAL
tf_sat = sat_box.text_frame
tf_sat.word_wrap = True
ps = tf_sat.paragraphs[0]
ps.text = "CONSTRAINED SATELLITE LINK\n\n"
ps.font.bold = True
ps.font.size = Pt(14)
ps.font.color.rgb = TEAL
ps2 = tf_sat.add_paragraph()
ps2.text = "▪ gRPC / MQTT over mTLS\n▪ Zstandard Compression\n▪ Root Hash: ~1 KB / 3 mins\n▪ Diff Payload: < 200 KB\n▪ Store-and-Forward Resilience"
ps2.font.size = Pt(13)
ps2.font.color.rgb = DARK_TEXT

# Right Box: Ship
ship_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(1.5), Inches(3.8), Inches(4.8))
ship_box.fill.solid()
ship_box.fill.fore_color.rgb = WHITE
ship_box.line.color.rgb = NAVY
tf_sp = ship_box.text_frame
tf_sp.word_wrap = True
psp = tf_sp.paragraphs[0]
psp.text = "SHIPBOARD EDGE (Target)\n\n"
psp.font.bold = True
psp.font.size = Pt(15)
psp.font.color.rgb = NAVY
psp2 = tf_sp.add_paragraph()
psp2.text = "1. Oracle DB (LogMiner / CDC)\n2. K3s Edge Hash Agent\n3. Local RocksDB State Store\n4. Ship Merkle Validator\n5. Edge OTel Buffer Collector"
psp2.font.size = Pt(13)
psp2.font.color.rgb = DARK_TEXT
note_box = s4.shapes.add_textbox(Inches(0.6), Inches(6.45), Inches(12.1), Inches(0.4))
note_box.text_frame.paragraphs[0].text = "Tip: Paste the rendered Mermaid sequence/topology diagram here for visual executive walkthroughs."
note_box.text_frame.paragraphs[0].font.size = Pt(11)
note_box.text_frame.paragraphs[0].font.italic = True
note_box.text_frame.paragraphs[0].font.color.rgb = MUTED_TEXT
add_footer(s4, 4)

#==============================================================================
#SLIDE 5: Hybrid Compute Topology
#==============================================================================

s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Distributed Compute Topology: Shore Datacenter vs. Vessel Edge", "INFRASTRUCTURE & TOPOLOGY")
add_styled_table(s5, 0.6, 1.45, 12.1, 4.5,
["Architectural Layer", "Shore Datacenter (Source of Truth)", "Shipboard Edge (Downstream Target)"],
[
["Database Engine", "MongoDB (Change Streams enabled via Oplog)", "Oracle DB (LogMiner / CDC trigger tables)"],
["Capture & Hash Agent", "Lightweight Go/Rust CDC Worker + Kafka/Redpanda", "Containerized Edge Agent (K3s) + Local RocksDB"],
["Reconciliation Engine", "Shore Coordinator Service (Canonical Merkle trees)", "Ship Validator Service (Compares local vs. Shore hashes)"],
["Network Transport", "MQTT / gRPC over mTLS + Zstandard compression", "Store-and-forward queue (survives satellite blackouts)"],
["Observability Plane", "Central OpenTelemetry Collector -> TimescaleDB/Tempo", "Edge OTel Collector (buffers telemetry during link loss)"]
], font_size=13)
add_bullets(s5, 0.6, 6.1, 12.1, 0.8, [
("Offline Resilience", "If the satellite link drops for 20+ minutes, the Ship queues local Oracle state hashes and reconciles immediately upon reconnection.")
], font_size=13)
add_footer(s5, 5)

#==============================================================================
#SLIDE 6: Unifying Siloed Event Streams
#==============================================================================

s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Breaking Tool Silos with OpenTelemetry & Canonical Taxonomy", "UNIFIED OBSERVABILITY")
add_bullets(s6, 0.7, 1.45, 11.9, 5.3, [
("Eliminating Manual Tool Hopping", "Replaces manual cross-checking across Grafana, Splunk, and Couchbase Console with a unified OpenTelemetry (OTel) ingestion pipeline."),
("End-to-End Trace Propagation", "Injects a deterministic correlation_id (VoyageID + GuestID + Timestamp) at shore ingestion, tracing through Couchbase, satellite WAN, and Oracle commit."),
("Canonical Error Taxonomy", "Standardizes every failure into a structured schema: [Domain | Severity | Failure_Mode | Auto_Remediable]."),
("ERR-FIN-001 (Critical / P1)", "Financial Settlement Ledger Mismatch — triggers immediate PagerDuty alert + auto-replay."),
("ERR-KYC-002 (High / P2) & ERR-NET-003 (Warn / P3)", "KYC Photo Hash Mismatch (routes to Guest Services pre-boarding) & Satellite Link Saturation (throttles non-critical sync).")
], font_size=15)
add_footer(s6, 6)

#==============================================================================
#SLIDE 7: Future-State Proactive Operations
#==============================================================================

s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Operational Transformation: From Reactive to Proactive Intelligence", "TARGET OPERATING MODEL")
add_bullets(s7, 0.7, 1.45, 11.9, 5.3, [
("Automated Self-Healing (0–5 Mins)", "When a record mismatch is isolated, Shore automatically publishes an Idempotent Replay Event for that Record_ID—resolving 85%+ of transient drops."),
("03:00 AM Synthetic Readiness Gates", "Automated verification sweeps run during the 2 AM – 5 AM settlement window, catching discrepancies 5+ hours before gangway opening."),
("Embarkation Readiness Scoreboard", "Single-pane executive dashboard displaying Green/Amber/Red vessel readiness (Financials 100% Synced, KYC Photos 99.9% Verified)."),
("Pre-Arrival Guest Outreach", "Unresolved KYC photo mismatches trigger push notifications via the cruise mobile app before guests enter the terminal."),
("Actionable Alert Payloads", "On-call engineers receive exact JSON field diffs and 1-click replay triggers inside Slack/PagerDuty instead of raw log dumps.")
], font_size=15)
add_footer(s7, 7)

#==============================================================================
#SLIDE 8: MVP Scope (8-Week Pilot)
#==============================================================================

s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "MVP Scope: Proving Value on 1 Pilot Vessel in 8 Weeks", "MVP DEFINITION")
add_bullets(s8, 0.7, 1.45, 11.9, 5.3, [
("Pilot Objective", "Eliminate critical financial settlement sync failures and gangway KYC bottlenecks on 1 flagship vessel within 8 weeks."),
("In-Scope Data Domains", "Priority 1: Financial Settlements & Folio Balances. Priority 2: Guest KYC Photo Metadata & Binary Hashes."),
("In-Scope Core Engine", "MongoDB Change Streams -> Oracle CDC, SHA-256 record/field hashing, and 3-minute Merkle-tree diffing over mTLS."),
("In-Scope Observability & Alerting", "OTel Collector unifying Splunk logs and Grafana dashboards, Canonical Error Taxonomy, and automated Slack/PagerDuty alerts."),
("Out-of-Scope (Deferred to Phase 2)", "Fleet-wide rollout (20+ vessels), autonomous write-backs without human approval, and Couchbase session-tier caching sync.")
], font_size=15)
add_footer(s8, 8)

#==============================================================================
#SLIDE 9: 8-Week Implementation Roadmap
#==============================================================================

s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "8-Week Agile Implementation Plan & Key Deliverables", "DELIVERY ROADMAP")
add_styled_table(s9, 0.6, 1.45, 12.1, 4.9,
["Timeline", "Delivery Phase", "Key Milestones & Deliverables"],
[
["Weeks 1–2", "Foundation & Discovery", "Canonical JSON schemas, SHA-256 hashing spec, OTel error taxonomy, Shore/Ship container provisioning, Baseline KPI capture."],
["Weeks 3–4", "Core Sync & Hash Engine", "MongoDB Change Stream & Oracle CDC connectors; Shore Coordinator & Ship Edge Validator services (Go/Python)."],
["Weeks 5–6", "Observability & Alerting", "OTel Collector deployment; Unified Grafana Embarkation Readiness Dashboard; PagerDuty/Slack alert integration."],
["Weeks 7–8", "Shadow Mode & Go-Live", "Run in parallel ('shadow mode') alongside legacy Python scripts across 2 live voyages; tune bandwidth throttling; cutover."]
], font_size=13)
add_footer(s9, 9)

#==============================================================================
#SLIDE 10: Team Composition, Effort & Commercials
#==============================================================================

s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Resource Plan, Effort & MVP Commercial Investment", "TEAM & COMMERCIALS")
add_styled_table(s10, 0.6, 1.45, 12.1, 3.8,
["Role", "Allocation", "Duration", "Total Hours", "Core Responsibilities"],
[
["Lead Solutions Architect", "50% FTE", "8 Weeks", "160 hrs", "Edge topology, mTLS security, architecture sign-off"],
["2x Senior Data/Backend Eng", "100% FTE each", "8 Weeks", "640 hrs", "Go/Python CDC workers, Merkle diff engine, Mongo/Oracle"],
["SRE / Observability Engineer", "100% FTE", "8 Weeks", "320 hrs", "OTel pipeline, Grafana readiness UI, Splunk normalization"],
["QA / Performance Engineer", "50% FTE", "8 Weeks", "160 hrs", "Satellite latency/packet-loss simulation & 20k-rec load tests"]
], font_size=12)
add_bullets(s10, 0.6, 5.45, 12.1, 1.5, [
("Professional Services (1,280 hrs @ $165/hr blended)", "$211,200"),
("Incremental Infrastructure & Licensing", "~$3,800 (Leverages existing Splunk/Grafana licenses + open-source OTel/K3s)"),
("Total MVP Investment", "$215,000 Fixed/T&M Cap — Payback achieved by preventing a single financial settlement failure.")
], font_size=14)
add_footer(s10, 10)

#==============================================================================
#SLIDE 11: Assumptions, Risks & Dependencies
#==============================================================================

s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Key Assumptions, Mitigations & Client Dependencies", "GOVERNANCE & RISK")
add_bullets(s11, 0.7, 1.45, 11.9, 5.3, [
("Assumption — MongoDB Oplog", "Shore MongoDB runs as a Replica Set or Sharded Cluster with Change Streams enabled and >= 24-hour oplog retention."),
("Assumption — Shipboard Compute", "Vessel infrastructure supports containerized Linux workloads (Docker/K3s) with low-latency LAN access to shipboard Oracle."),
("Assumption — Bandwidth Ceiling", "20 MB / 5-min peak delta compresses to < 1.5 MB / 5-min of SHA-256 hash traffic (< 5 Kbps average WAN utilization)."),
("Dependency — Database Access", "Cruise line IT provides read-only CDC service accounts for shore MongoDB and shipboard Oracle (LogMiner) by Week 2."),
("Dependency — Network & Test Rig", "Firewall ports opened for gRPC/MQTT over mTLS and access to a satellite WAN simulator (600ms+ RTT) by Week 3.")
], font_size=15)
add_footer(s11, 11)
output_file = "/docs/Embarkation_Modernization_Proposal.pptx"
prs.save(output_file)
print(f"Presentation saved successfully as {output_file}")