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

# Brand Color Palette
NAVY = RGBColor(15, 39, 68)
TEAL = RGBColor(0, 128, 128)
LIGHT_BG = RGBColor(244, 247, 250)
WHITE = RGBColor(255, 255, 255)
DARK_TEXT = RGBColor(33, 37, 41)
MUTED_TEXT = RGBColor(100, 110, 125)
CORAL = RGBColor(185, 28, 28)
SOFT_RED = RGBColor(254, 226, 226)
SOFT_TEAL = RGBColor(225, 242, 245)

def add_header(slide, title_text, category_text="EMBARKATION MODERNIZATION PROPOSAL"):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_BG

    banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
    banner.fill.solid()
    banner.fill.fore_color.rgb = NAVY
    banner.line.fill.background()

    accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = TEAL
    accent_bar.line.fill.background()

    cat_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.18), Inches(12), Inches(0.3))
    p_cat = cat_box.text_frame.paragraphs[0]
    p_cat.text = category_text
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = RGBColor(120, 210, 210)

    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.45), Inches(12.1), Inches(0.6))
    p_title = title_box.text_frame.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(23)
    p_title.font.bold = True
    p_title.font.color.rgb = WHITE

def add_footer(slide, page_num):
    footer_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.3))
    p = footer_box.text_frame.paragraphs[0]
    p.text = f"Confidential — Cruise Line Solutions Architecture & Delivery Proposal   |   Slide {page_num}"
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

    for col_idx, h_text in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = Pt(font_size + 1)
        p.font.color.rgb = WHITE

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
# SLIDE 1: Executive Summary
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
add_header(s1, "From Reactive Firefighting to 3-Minute Proactive Assurance", "EXECUTIVE SUMMARY")
add_bullets(s1, 0.7, 1.45, 11.9, 5.2, [
    ("Current Business Risk", "Manual 4-hour reconciliation scripts, siloed tools (Grafana, Splunk, Couchbase), and satellite bandwidth caps cause gangway queues and recurring financial settlement failures."),
    ("Target Solution", "Edge-computed SHA-256 Merkle-Tree Reconciliation Engine paired with an OpenTelemetry (OTel) Unified Observability Pipeline."),
    ("Cost Reduction", "95% drop in manual reconciliation labor and >92% reduction in satellite WAN sync traffic (< 1.5 MB vs. 20 MB deltas)."),
    ("Customer Satisfaction & Revenue", "80% fewer gangway diversions (+12 pt Day-1 NPS lift -> +2.0% correlated revenue impact) and zero un-synced settlement leakage."),
    ("Land-and-Expand Foundation", "Establishes a clean, governed Shore-to-Ship data backbone ready for fleet-wide scaling and a Phase 2 Embarkation ML Feature Store.")
], font_size=15)
add_footer(s1, 1)

# ==============================================================================
# SLIDE 2: Business Value & Executive KPI Scorecard
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Business Value Scorecard: Cost, Revenue & CSAT Impact", "MEASURABLE BUSINESS OUTCOMES")
add_styled_table(s2, 0.6, 1.45, 12.1, 4.3,
    ["Value Pillar", "Core KPI Metric", "Measurement Source", "Current Baseline", "Post-MVP Target"],
    [
        ["Cost Reduction", "Manual Ops & Script Labor", "Ops timesheets & PagerDuty", "~4 hrs / voyage", "< 10 mins / voyage (-95%)"],
        ["Cost Reduction", "Sync Satellite Bandwidth", "WAN accelerator / MQTT telemetry", "~20 MB / 5-min delta", "< 1.5 MB / 5-min (-92%)"],
        ["Customer Sat (CSAT)", "Gangway Exception Rate", "Terminal scanner & Guest Services", "High Day-1 queue spikes", "-80% gangway diversions"],
        ["Customer Sat (CSAT)", "Embarkation Day-1 NPS", "Mobile app post-boarding pulse", "Baseline fleet average", "+12 pt lift (~+2.0% Rev correlation)"],
        ["Revenue Protection", "Settlement Sync Leakage", "Financial ledger & audit logs", "~2 major failures / yr", "Zero un-synced settlements"],
        ["Revenue Growth", "Day-1 Onboard Spend Velocity", "Shipboard POS (first 6 hours)", "Baseline per-pax spend", "+3% to +5% Day-1 spend"]
    ], font_size=12)
add_bullets(s2, 0.6, 5.95, 12.1, 1.0, [
    ("Empirical Value Link", "Industry benchmarks link every +3-point CSAT gain to +0.5% revenue growth—making smooth gangway boarding a direct top-line driver.")
], font_size=13)
add_footer(s2, 2)

# ==============================================================================
# SLIDE 3: Current State vs. Target State Block Architecture
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Current State vs. Target State Block Architecture", "ARCHITECTURAL TRANSFORMATION")

# Left Block: Current State
old_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.45), Inches(5.8), Inches(5.2))
old_box.fill.solid()
old_box.fill.fore_color.rgb = SOFT_RED
old_box.line.color.rgb = CORAL
tf_old = old_box.text_frame
tf_old.word_wrap = True
p0 = tf_old.paragraphs[0]
p0.text = "CURRENT STATE: Manual, Siloed & Reactive\n\n"
p0.font.bold = True
p0.font.size = Pt(16)
p0.font.color.rgb = CORAL
p1 = tf_old.add_paragraph()
p1.text = (
    "▪ Ingestion & Sync: Batch Python scripts take up to 4 hours per voyage; raw 20 MB deltas saturate satellite links.\n\n"
    "▪ Blind Spots: 2 AM – 5 AM settlement drops go undetected until passengers scan badges at the gangway.\n\n"
    "▪ Tool Silos: Operators manually correlate Grafana, Splunk, and Couchbase Console without shared IDs.\n\n"
    "▪ Business Impact: Angry guests at Service Desk, delayed sail-aways, and uncollected revenue."
)
p1.font.size = Pt(13)
p1.font.color.rgb = DARK_TEXT

# Right Block: Target State
new_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.45), Inches(5.8), Inches(5.2))
new_box.fill.solid()
new_box.fill.fore_color.rgb = SOFT_TEAL
new_box.line.color.rgb = TEAL
tf_new = new_box.text_frame
tf_new.word_wrap = True
pn0 = tf_new.paragraphs[0]
pn0.text = "TARGET STATE: Edge-Hashed, Unified & Proactive\n\n"
pn0.font.bold = True
pn0.font.size = Pt(16)
pn0.font.color.rgb = NAVY
pn1 = tf_new.add_paragraph()
pn1.text = (
    "▪ Edge Hashing: Shore (MongoDB CDC) & Ship (Oracle CDC) compute SHA-256 digests locally; exchange ~1 KB Merkle roots.\n\n"
    "▪ 3-Minute SLA: Mismatches isolated at field level in < 3 mins using < 1.5 MB WAN bandwidth.\n\n"
    "▪ Unified OTel Plane: Single correlation_id across Mongo, Couchbase, and Oracle with canonical error taxonomy.\n\n"
    "▪ Self-Healing: Idempotent replay fixes 85%+ of drops automatically before boarding starts."
)
pn1.font.size = Pt(13)
pn1.font.color.rgb = DARK_TEXT
add_footer(s3, 3)

# ==============================================================================
# SLIDE 4: Low-Bandwidth Edge Reconciliation Protocol
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Bandwidth-Optimized 3-Tier Merkle Reconciliation Protocol", "DATA ENGINEERING & SYNC DESIGN")
add_bullets(s4, 0.7, 1.45, 11.9, 5.3, [
    ("Deterministic Canonical Hashing", "Structured records (Voyage, Guest, Financial) are sorted by JSON key and hashed with SHA-256 locally at Shore and Ship."),
    ("Zero-Transfer KYC Photo Validation", "Binary photos never cross the satellite link for validation; both sides compute MD5/SHA-256 + byte-size on write and compare 64-byte strings."),
("Tier 1 — Window Merkle Root (Every 3 Mins)", "Exchange a single ~1 KB root hash per 5-minute tumbling window. If roots match, zero additional network traffic occurs."),
("Tier 2 — Bucket Partition Drill-Down", "On root mismatch, exchange sub-tree hashes only for divergent partitions (e.g., Voyage X - Financial Settlements)."),
("Tier 3 — Field-Level Diff & Idempotent Replay", "Transmit exact Record_ID + Field_Hash_Map (~50–200 KB) and trigger an idempotent replay event to heal Ship Oracle.")
], font_size=15)
add_footer(s4, 4)

# ==============================================================================
# SLIDE 5: Hybrid Compute Topology
# ==============================================================================

s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Distributed Compute Topology: Shore Datacenter vs. Vessel Edge", "INFRASTRUCTURE TOPOLOGY")
add_styled_table(s5, 0.6, 1.45, 12.1, 4.5,
["Architectural Layer", "Shore Datacenter (Source of Truth)", "Shipboard Edge (Downstream Target)"],
[
["Database Engine", "MongoDB (Change Streams enabled via Oplog)", "Oracle DB (LogMiner / CDC trigger tables)"],
["Capture & Hash Agent", "Lightweight Go/Python CDC Worker + Kafka/Redpanda", "Containerized Edge Agent (K3s) + Local RocksDB"],
["Reconciliation Engine", "Shore Coordinator Service (Canonical Merkle trees)", "Ship Validator Service (Compares local vs. Shore hashes)"],
["Network Transport", "MQTT / gRPC over mTLS 1.3 + Zstandard compression", "Store-and-forward queue (survives satellite blackouts)"],
["Observability Plane", "Central OpenTelemetry Collector -> TimescaleDB/Tempo", "Edge OTel Collector (buffers telemetry during link loss)"]
], font_size=13)
add_bullets(s5, 0.6, 6.1, 12.1, 0.8, [
("Offline Resilience", "During 20–60 minute satellite blackouts, Ship queues local Oracle commits in RocksDB and reconciles automatically upon reconnection.")
], font_size=13)
add_footer(s5, 5)

#==============================================================================
#SLIDE 6: Unifying Siloed Event Streams
#==============================================================================

s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Eliminating Tool Silos with OpenTelemetry & Error Taxonomy", "UNIFIED OBSERVABILITY")
add_bullets(s6, 0.7, 1.45, 11.9, 5.3, [
("Single Correlation Plane", "Replaces manual cross-checking across Grafana, Splunk, and Couchbase Console with a unified OpenTelemetry (OTel) ingestion pipeline."),
("End-to-End Trace Propagation", "Injects a deterministic correlation_id (VoyageID + GuestID + Timestamp) at shore ingestion, tracing through Couchbase, WAN, and Oracle."),
("Canonical Error Taxonomy", "Standardizes every failure into a structured schema: [Domain | Severity | Failure_Mode | Auto_Remediable]."),
("ERR-FIN-001 (Critical / P1)", "Financial Settlement Ledger Mismatch — triggers immediate PagerDuty alert + idempotent auto-replay."),
("ERR-KYC-002 (High / P2) & ERR-NET-003 (Warn / P3)", "KYC Photo Hash Mismatch (routes to Guest Services pre-boarding) & Satellite Link Saturation (throttles non-critical sync).")
], font_size=15)
add_footer(s6, 6)

#==============================================================================
#SLIDE 7: Future-State Proactive Operations
#==============================================================================

s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Target Operating Model: From Reactive to Proactive Intelligence", "PROACTIVE OPERATIONS")
add_bullets(s7, 0.7, 1.45, 11.9, 5.3, [
("Automated Self-Healing (0–5 Mins)", "When a record mismatch is isolated, Shore automatically publishes an Idempotent Replay Event—resolving 85%+ of transient drops."),
("03:00 AM Synthetic Readiness Gates", "Automated verification sweeps run during the 2 AM – 5 AM settlement window, catching discrepancies 5+ hours before gangway opening."),
("Embarkation Readiness Scoreboard", "Single-pane executive dashboard displaying Green/Amber/Red vessel readiness (Financials 100% Synced, KYC Photos 99.9% Verified)."),
("Pre-Arrival Guest Outreach", "Unresolved KYC photo mismatches trigger push notifications via the cruise mobile app before guests enter the terminal."),
("Actionable Alert Payloads", "On-call engineers receive exact JSON field diffs and 1-click replay triggers inside Slack/PagerDuty instead of raw log dumps.")
], font_size=15)
add_footer(s7, 7)

#==============================================================================
#SLIDE 8: QA & Chaos Engineering Test Case Matrix
#==============================================================================

s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Delivery Excellence: Automated QA & Satellite Chaos Test Suite", "QUALITY ASSURANCE & CI/CD GOVERNANCE")
add_styled_table(s8, 0.6, 1.45, 12.1, 4.9,
["Test ID", "Scenario", "Simulated Condition", "Validated Outcome & Business Guardrail"],
[
["TC-01", "Deterministic Hashing", "Identical record with shuffled JSON keys", "Identical SHA-256 digest; zero false-positive ops alerts."],
["TC-02", "3:00 AM Settlement Drop", "50 financial records blocked from Ship", "Caught in < 3 mins (ERR-FIN-001); auto-replayed before boarding."],
["TC-03", "KYC Photo Mismatch", "Updated passport photo binary on Shore", "Detected via 32-byte MD5 diff (ERR-KYC-002); zero image WAN load."],
["TC-04", "30-Min Satellite Blackout", "WAN link severed via Toxiproxy (0 Kbps)", "Ship buffers commits in RocksDB; reconciles in < 90s on reconnect."],
["TC-05", "600ms RTT & Packet Loss", "600ms latency + 3% loss + 512 Kbps cap", "Completes in < 45s using < 1.2 MB bandwidth (CI/CD release gate)."],
["TC-06", "Idempotent Replay Safety", "Duplicate replay triggered 3x under jitter", "Applied exactly once via correlation_id; zero duplicate guest billing."]
], font_size=11)
add_footer(s8, 8)

#==============================================================================
#SLIDE 9: MVP Scope (8-Week Pilot)
#==============================================================================

s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "MVP Scope: Proving Value on 1 Pilot Vessel in 8 Weeks", "MVP DEFINITION")
add_bullets(s9, 0.7, 1.45, 11.9, 5.3, [
("Pilot Objective", "Eliminate critical financial settlement sync failures and gangway KYC bottlenecks on 1 flagship vessel within 8 weeks."),
("In-Scope Data Domains", "Priority 1: Financial Settlements & Folio Balances. Priority 2: Guest KYC Photo Metadata & Binary Hashes."),
("In-Scope Core Engine", "MongoDB Change Streams -> Oracle CDC, SHA-256 record/field hashing, and 3-minute Merkle-tree diffing over mTLS."),
("In-Scope Observability & Alerting", "OTel Collector unifying Splunk logs and Grafana dashboards, Canonical Error Taxonomy, and automated Slack/PagerDuty alerts."),
("Out-of-Scope (Deferred to Phase 2)", "Fleet-wide rollout (20+ vessels), autonomous write-backs without human approval, and Couchbase session-tier caching sync.")
], font_size=15)
add_footer(s9, 9)

#==============================================================================
#SLIDE 10: 8-Week Implementation Roadmap
#==============================================================================

s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "8-Week Agile Implementation Plan & Key Deliverables", "DELIVERY ROADMAP")
add_styled_table(s10, 0.6, 1.45, 12.1, 4.9,
["Timeline", "Delivery Phase", "Key Milestones & Deliverables"],
[
["Weeks 1–2", "Foundation & Discovery", "Canonical JSON schemas, SHA-256 hashing spec, OTel error taxonomy, Shore/Ship container provisioning, Baseline KPI capture."],
["Weeks 3–4", "Core Sync & Hash Engine", "MongoDB Change Stream & Oracle CDC connectors; Shore Coordinator & Ship Edge Validator services (Go/Python)."],
["Weeks 5–6", "Observability & Alerting", "OTel Collector deployment; Unified Grafana Embarkation Readiness Dashboard; PagerDuty/Slack alert integration."],
["Weeks 7–8", "Shadow Mode & Go-Live", "Run in parallel ('shadow mode') alongside legacy Python scripts across 2 live voyages; tune bandwidth throttling; cutover."]
], font_size=13)
add_footer(s10, 10)

#==============================================================================
#SLIDE 11: Team Composition, Effort & Commercials
#==============================================================================

s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Resource Plan, Effort & MVP Commercial Investment", "TEAM & COMMERCIALS")
add_styled_table(s11, 0.6, 1.45, 12.1, 3.8,
["Role", "Allocation", "Duration", "Total Hours", "Core Responsibilities"],
[
["Lead Delivery & Solutions Arch", "50% FTE", "8 Weeks", "160 hrs", "Client advisory, edge topology, mTLS governance, KPI sign-off"],
["2x Senior Data/Backend Eng", "100% FTE each", "8 Weeks", "640 hrs", "Go/Python CDC workers, Merkle diff engine, Mongo/Oracle"],
["SRE / Observability Engineer", "100% FTE", "8 Weeks", "320 hrs", "OTel pipeline, Grafana readiness UI, Splunk normalization"],
["QA / Chaos Test Engineer", "50% FTE", "8 Weeks", "160 hrs", "Toxiproxy satellite simulation & CI/CD SLA gate automation"]
], font_size=12)
add_bullets(s11, 0.6, 5.45, 12.1, 1.5, [
("Professional Services (1,280 hrs @ $165/hr blended)", "$211,200"),
("Incremental Infrastructure & Licensing", "~$3,800 (Leverages existing Splunk/Grafana licenses + open-source OTel/K3s)"),
("Total MVP Investment", "$215,000 Fixed/T&M Cap — Immediate ROI by preventing a single major financial settlement failure.")
], font_size=14)
add_footer(s11, 11)

#==============================================================================
#SLIDE 12: Land & Expand — Growing the Account Beyond MVP
#==============================================================================

s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Beyond MVP: Scaling Value & Account Expansion Roadmap", "LAND & EXPAND STRATEGY")
add_styled_table(s12, 0.6, 1.45, 12.1, 4.3,
["Horizon", "Engagement Expansion", "Client Business Value", "Account Growth Impact"],
[
["Horizon 1 (Weeks 1–8)", "Pilot Vessel Sync & OTel MVP", "Eliminates 4-hr scripts, 2 AM settlement failures, and gangway queues.", "Initial $215k 'Land' engagement proving measurable ROI."],
["Horizon 2 (Months 3–6)", "Fleet-Wide Rollout (20+ Ships) & Self-Healing", "Standardizes embarkation observability across entire global fleet.", "Expands into multi-vessel managed delivery pod (8–10 FTEs)."],
["Horizon 3 (Months 6–12)", "Embarkation & Onboard ML Feature Store", "Turns clean real-time Shore-to-Ship stream into ML features for dynamic gangway staffing & Day-1 POS offers.", "High-margin Data Science & AI upsell on clean data foundation."]
], font_size=12)
add_bullets(s12, 0.6, 5.95, 12.1, 1.0, [
("Reusable IP Accelerator", "Packages 'CruiseSync-OTel Core' as a repeatable firm accelerator for maritime, aviation, and edge-retail clients.")
], font_size=13)
add_footer(s12, 12)

#==============================================================================
#SLIDE 13: Assumptions & Dependencies
#==============================================================================

s13 = prs.slides.add_slide(blank_layout)
add_header(s13, "Key Assumptions, Mitigations & Client Dependencies", "GOVERNANCE & RISK")
add_bullets(s13, 0.7, 1.45, 11.9, 5.3, [
("Assumption — MongoDB Oplog", "Shore MongoDB runs as a Replica Set or Sharded Cluster with Change Streams enabled and >= 24-hour oplog retention."),
("Assumption — Shipboard Compute", "Vessel infrastructure supports containerized Linux workloads (Docker/K3s) with low-latency LAN access to shipboard Oracle."),
("Assumption — Bandwidth Ceiling", "20 MB / 5-min peak delta compresses to < 1.5 MB / 5-min of SHA-256 hash traffic (< 5 Kbps average WAN utilization)."),
("Dependency — Database Access", "Cruise line IT provides read-only CDC service accounts for shore MongoDB and shipboard Oracle (LogMiner) by Week 2."),
("Dependency — Network & Test Rig", "Firewall ports opened for gRPC/MQTT over mTLS and access to a satellite WAN simulator (600ms+ RTT) by Week 3.")
], font_size=15)
add_footer(s13, 13)
output_file = "Embarkation_Modernization_Proposal.pptx"
prs.save(output_file)
print(f"Presentation saved successfully as {output_file}")