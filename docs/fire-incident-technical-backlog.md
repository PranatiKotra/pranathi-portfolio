# Fire Incident pipeline: technical improvement backlog

Status: proposed work, not implemented or validated during the portfolio redesign. Scope: the public `PranatiKotra/databricks-fire-incidents-pipeline` repository. Source reviewed on 9 December 2026. This document is separate from the portfolio's completed website changes.

## Evidence baseline

`src/delta_tables.sql` contains CSV views, type/date conversion, Delta materialization and analytical SQL. `src/streaming_pipeline.py` configures explicit schemas, Auto Loader schema locations and checkpointed table writes. `src/dlt_pipeline.sql` defines Bronze/Silver/Gold dependencies and aggregates. Saved public notebook exports support selected historical batch and streaming operations; they do not demonstrate a fully validated production system. The DLT evidence does not establish a successful deployed run.

The source-backed architecture has three separate implementations. Do not join them into a purported production flow or infer orchestration, quality guarantees or benchmark results from configuration alone.

## P0: establish repeatability and correctness

### F01 - CSV header and schema validation

**Observed gap:** Python `cloudFiles` CSV reads do not explicitly set the header option, unlike the batch and DLT readers. Explicit schemas and inferred CSV column names need reconciliation. The DLT Silver selections include source column names that must match actual CSV headers.

**Tasks:** create tiny redistributable CSV fixtures for calls and incidents. Document expected field names, order, types and date formats. Explicitly configure headers in the intended path; validate mappings before processing full inputs. Decide how unexpected, missing and corrupt columns are handled. Test quoted commas, blank values, malformed dates, reordered columns and accidental repeated header rows. Assess ZIP-code representation rather than silently coercing it.

**Acceptance evidence:** fixture files, expected canonical schema, automated assertions, a successful and a deliberately failing test, and a saved schema/row sample showing headers are never ingested as records. Record configuration per implementation path; do not assume the three paths produce identical outputs.

### F02 - Reproducible pipeline execution

**Observed gap:** environment-specific DBFS paths, externally staged input data and notebook context prevent a clean checkout from reproducing the work.

**Tasks:** document a compatible Databricks environment and required features, dataset origin and usage terms, input acquisition or fixture generation, catalog/schema setup, permissions and ordered execution. Parameterize source, table, schema and checkpoint locations. Provide a minimal reproducible batch path before extending streaming and DLT. Keep credentials out of code, exports and screenshots.

**Acceptance evidence:** a new workspace or clean logical environment can run the documented example using only the repository, declared prerequisites and authorized data. Save redacted configuration, source version, input checksums, runtime details, commands and expected correctness checks. Any external prerequisite is explicit.

### F03 - Streaming checkpoint recovery

**Observed gap:** checkpoint locations are configured, but failure and restart behavior is not independently tested.

**Tasks:** use isolated test inputs and a checkpoint per query. Ingest a known first batch, stop the query, add another batch, then restart the same query with the same checkpoint. Compare keys, counts and aggregates against the expected input. Test interrupted writes and document which schema/query changes are restart-compatible. Treat deletion of a checkpoint as a deliberate replay scenario, not a normal recovery procedure.

**Acceptance evidence:** a test log and assertions demonstrate the chosen recovery scenario without missing records or unintended replay. Include the exact query, checkpoint identity and failure conditions. Do not claim end-to-end exactly-once behavior from this test alone.

### F04 - Duplicate handling

**Observed gap:** incremental file discovery and write checkpoints do not establish business-record deduplication. Fire-call datasets can contain multiple dispatched units per incident, so IncidentNumber alone may not be a unique row key.

**Tasks:** profile candidate identifiers such as call/unit/row identity for each dataset. Document what counts as a legitimate repeated event versus an unwanted duplicate. Test replayed files, identical records in different files and corrected source records. Choose append, deduplication or upsert behavior based on those semantics; evaluate watermark/state retention only if event-time streaming deduplication is appropriate.

**Acceptance evidence:** explicit key and correction policy, duplicate fixtures, expected retained rows, and assertions covering restart and replay. Record any late-data trade-off. Do not advertise MERGE, CDC or watermarking until actually implemented and tested.

## P1: validate quality and declarative execution

### F05 - Data-quality tests

**Observed gap:** DESCRIBE, counts, samples and casts support inspection but do not establish automated quality controls. No reviewed DLT EXPECT constraints or quarantine handling are present.

**Tasks:** test required identifiers, parse failures, admissible numerical values, source-to-target reconciliation and aggregate correctness on small fixtures. Define acceptable nulls and do not invent domain rules. Decide which failures reject a batch, quarantine a record or generate a warning. Add repeatable unit/transformation tests and environment-specific integration checks.

**Acceptance evidence:** passing valid-fixture tests, intentional failures for malformed records, visible quality summaries and verified rejected/quarantined records. Publish the rule definitions and limitations with the results.

### F06 - DLT execution validation

**Observed gap:** the SQL expresses dependencies; the saved evidence reflects syntax validation rather than a demonstrated deployed pipeline.

**Tasks:** verify the source syntax against the chosen current Databricks runtime and pipeline product terminology. Configure an actual nonproduction pipeline, source paths, catalog/schema and permissions. Validate both fire-call and incident flows, matching exact Bronze column names to Silver selections. Check Gold aggregates against independent fixture SQL. Add quality expectations only after defining justified rules.

**Acceptance evidence:** redacted pipeline configuration, a successful update/run identifier and timestamp, dependency graph, table schemas and independent expected-versus-actual results. Include a subsequent incremental update and failure example. A syntax check alone does not satisfy acceptance.

## P2: measure performance and establish deployment evidence

### F07 - Measured processing performance

**Observed gap:** no trustworthy throughput, latency, cost or recovery benchmark is available. Historical query-result values are analytical outputs, not processing-performance measurements.

**Tasks:** define input size and distribution, file count, runtime, compute, trigger settings, warm/cold state and correctness checks. Measure a bounded batch and a controlled incremental workload. Distinguish end-to-end file-arrival latency, processing time and query latency. Capture actual rows/bytes processed, elapsed time, microbatch progress and compute cost when available. Repeat enough runs to report variation and sample count; disclose caching and retries.

**Acceptance evidence:** reproducible benchmark script, raw per-run measurements, hardware/runtime configuration, correct output assertions and a transparent summary with units. Avoid unsupported scale or reliability claims. Optimize only after identifying a measured bottleneck.

### F08 - Actual deployment evidence

**Observed gap:** no complete deployed orchestration, operational monitoring or production run is independently established.

**Tasks:** first define the target as a learning/demo environment. Add versioned deployment configuration or documented job/pipeline creation, environment parameters, minimal permissions, schedule/trigger choice, failure notification and teardown instructions. Keep secrets outside repository exports. Establish monitoring and runbook behavior before claiming operation beyond a demonstration.

**Acceptance evidence:** source commit, redacted environment configuration, successful run history with timestamps, output validation, failure handling and instructions to reproduce and remove resources. Mark evidence as demo or production accurately; a portfolio screenshot does not establish ongoing production operation.

## Portfolio update gate

Update the case study only when the corresponding acceptance evidence exists. Keep historical observations distinguishable from newly executed validation. Add real screenshots with provenance and redact account IDs, personal tokens and confidential inputs. Keep known limitations until resolved by evidence. No Fire Incident repository code, remote branches or deployments were modified as part of this backlog.
