
Business Requirements Document (BRD)

• 1. Executive Purpose: Modernize the shore-to-ship data synchronization and observability layer for a large cruise line to eliminate manual 4-hour reconciliation delays, prevent gangway boarding bottlenecks, and stop financial settlement revenue leakage.
• 2. Business Objectives & Success Criteria:
	• OBJ-01 (Speed): Reduce reconciliation and alert latency from 240 minutes (4 hours) to ≤ 3–5 minutes.
	• OBJ-02 (Bandwidth): Reduce WAN sync data transfer by > 90% (from ~20 MB deltas to < 1.5 MB per 5-minute window) to respect maritime satellite constraints.
	• OBJ-03 (Revenue Protection): Eliminate un-synced financial settlements (currently ~2 critical failures/year) by catching discrepancies during the 02:00 AM – 05:00 AM processing window.
	• OBJ-04 (Guest Experience): Reduce gangway KYC/document diversions by 80% via pre-arrival mobile resolution.
• 3. Scope:
	• In-Scope (MVP): 1 Pilot Vessel; Financial Settlements & Guest KYC Photo Metadata; MongoDB-to-Oracle CDC & Merkle validation; Unified OpenTelemetry logging; Slack/PagerDuty alerting.
	• Out-of-Scope (MVP): Fleet-wide rollout (20+ ships), autonomous write-backs without human approval, Couchbase session-tier caching.