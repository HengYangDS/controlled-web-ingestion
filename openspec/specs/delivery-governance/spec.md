# Delivery Governance

## Purpose

Delivery governance keeps Controlled Web Ingestion publication reproducible,
evidence-bound, and independent of any unreviewed local execution path.

## Requirements

### Requirement: Delivery governance preserves controlled authority

The repository SHALL preserve its policy, evidence, and protected-publication
boundaries when it changes a hosted delivery projection.

#### Scenario: a hosted delivery change is proposed

- **WHEN** a change introduces or modifies a hosted delivery projection
- **THEN** it identifies the affected repository authority, verification command,
  protection boundary, and evidence limitation
- **AND** it does not widen ingestion targets, data classes, runtime topology,
  persistent storage, or integration surfaces by implication

### Requirement: Hosted delivery planes remain independent and complete

The repository SHALL treat GitHub as its sole complete hosted repository and CI/CD plane, and SHALL use repository-owned owner commands through a thin workflow projection.

#### Scenario: a candidate is prepared for hosted publication

- **WHEN** a candidate is presented for release
- **THEN** the same reviewed candidate head is pushed to the GitHub repository
- **AND** GitHub Actions executes its required jobs on that head
- **AND** no other hosted plane is declared or required

### Requirement: Protected publication requires current platform evidence

The repository SHALL require current GitHub Actions and protected-main evidence before declaring an implementation release complete.

#### Scenario: one hosted platform is unavailable

- **WHEN** GitHub repository, protection, runner, or network state is unavailable
- **THEN** the affected publication remains blocked
- **AND** historical evidence, direct pushes, personal runners, and automatic publication from another platform do not substitute for current platform evidence

### Requirement: Delivery projections preserve reviewable text layout

The repository SHALL define a single cross-format text-layout convention for
reviewed source, documentation, and configuration. The convention SHALL use
one blank line between adjacent semantic units, reserve two blank lines for
Python module-level definitions, and prohibit decorative blank lines in JSON
and JSONL.

#### Scenario: tracked documentation or configuration is verified

- **WHEN** repository-owned documentation verification runs
- **THEN** it rejects missing final newlines, trailing whitespace, three or
  more consecutive blank lines, and blank lines in JSON or JSONL
- **AND** it does not mutate serialized evidence or runtime outputs

### Requirement: Local carrier closure preserves outstanding hosted obligations

The repository SHALL archive a completed local delivery carrier before that carrier reaches a candidate branch. Archiving a local projection carrier SHALL preserve its proof history but SHALL NOT close GitHub's independent hosted obligations, which remain in the canonical delivery-governance requirements and publication reference until platform receipts exist.

#### Scenario: local projection evidence is archived before hosted release

- **WHEN** a completed local delivery projection carrier is archived before candidate integration
- **THEN** its dated local proof remains available as local evidence
- **AND** GitHub publication remains incomplete until GitHub records its own candidate parity, hosted CI, protection, and protected-main evidence
- **AND** no active local closure carrier is promoted to the candidate branch
