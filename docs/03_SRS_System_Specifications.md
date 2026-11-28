
System Requirements Specification (SRS)

• 1. Non-Functional Requirements (NFRs):
	• NFR-01 (Throughput): Process up to 10,000 embarkation records and 20,000 transactional deltas within a 5-minute window.
	• NFR-02 (Network Resilience): Ship edge agent must buffer local hashes in RocksDB/SQLite during satellite blackouts (up to 60 minutes) and reconcile automatically upon reconnection without data loss.
	• NFR-03 (Security): All shore-to-ship traffic must use mTLS 1.3 over gRPC/MQTT with Zstandard (zstd) payload compression.
	• NFR-04 (Determinism): JSON field ordering or whitespace differences must never alter record SHA-256 digests.