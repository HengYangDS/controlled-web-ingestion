Every command here is light.

## 1. The preamble

- [x] 1.1 In `CHANGELOG.md`, replace the versioned convention sentence with the sentence ETHOS
      declares, keeping the repository's own opening sentence (design decisions 1 and 3). Done when
      the ETHOS 0.2.0-beta.14 checker `ethos.repository.release.changelog.preamble_errors` reads
      this file without an error.
- [x] 1.2 Remove the `Unreleased` entry that records the switch to Keep a Changelog 2.0.0 (design
      decision 2).
- [x] 1.3 Confirm no released entry changed: the diff shows changes in the preamble and in
      `Unreleased` only (design decision 4).

## 2. Check

- [x] 2.1 Run the repository's check `mise run check` on the lane's head, under a host ticket when
      it keeps more than two cores busy, and record the result here. Done when it passes.
      (2026-12-08: `mise run check` passed — every step exit 0, 340 commits scanned by gitleaks
      with no leak.)
