
Product Requirements Document (PRD)

• 1. User Personas & User Stories:
	• Persona 1 — Shore Finance Operations Analyst: "As a Finance Analyst, I want an automated P1 alert at 3:05 AM with exact record diffs whenever a settlement batch fails to sync to the ship, so I can resolve it hours before boarding starts."
	• Persona 2 — Shipboard Guest Services Officer: "As a Guest Services Officer, I want a pre-boarding list of guests with mismatched KYC photos, so we can notify them via the mobile app before they reach the gangway."
	• Persona 3 — Site Reliability Engineer (SRE): "As an SRE, I want logs from MongoDB, Couchbase, and Ship Oracle correlated under one correlation_id and error taxonomy in Grafana, so I don't have to manually search 4 separate tools."
• 2. Functional Requirements:
	• FR-01: System shall ingest MongoDB Oplog change streams and Oracle CDC commits continuously.
	• FR-02: System shall normalize records into canonical JSON and compute deterministic SHA-256 hashes locally at Shore and Ship.
	• FR-03: System shall exchange Merkle Root hashes every 3 minutes; raw/field diffs shall only transmit if root hashes diverge.
	• FR-04: System shall support idempotent, single-record replay from Shore to Ship upon operator approval (or auto-heal policy).