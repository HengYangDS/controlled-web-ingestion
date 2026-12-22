## MODIFIED Requirements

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

### Requirement: Local carrier closure preserves outstanding hosted obligations

The repository SHALL archive a completed local delivery carrier before that carrier reaches a candidate branch. Archiving a local projection carrier SHALL preserve its proof history but SHALL NOT close GitHub's independent hosted obligations, which remain in the canonical delivery-governance requirements and publication reference until platform receipts exist.

#### Scenario: local projection evidence is archived before hosted release

- **WHEN** a completed local delivery projection carrier is archived before candidate integration
- **THEN** its dated local proof remains available as local evidence
- **AND** GitHub publication remains incomplete until GitHub records its own candidate parity, hosted CI, protection, and protected-main evidence
- **AND** no active local closure carrier is promoted to the candidate branch

## REMOVED Requirements

### Requirement: GitLab CI runs only on the declared project runner pair

**Reason**: The GitLab project and its runner pair are removed; GitHub is the sole hosted delivery plane.

**Migration**: None; no GitLab pipeline or runner contract remains.
