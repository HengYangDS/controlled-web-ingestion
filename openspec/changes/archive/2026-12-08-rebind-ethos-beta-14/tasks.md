# Tasks

## 1. Runtime

- [x] 1.1 Bind the repository family to the 0.2.0-beta.14 runtime, installed with native Mise from
      the release's own declaration, whose manifest names the tagged commit and whose files equal
      the manifest's inventory, through its console's `hook install`, keeping 0.2.0-beta.12 as the
      rollback; done when CURRENT names the 0.2.0-beta.14 runtime and ROLLBACK the 0.2.0-beta.12
      one, and `ethos status` reports the lane ready.
- [x] 1.2 Name 0.2.0-beta.14 in the README's status; done when the documentation gates pass.

## 2. Checks

- [x] 2.1 Run the lane's documentation gates and the projection check on 0.2.0-beta.14; done when
      every documentation gate passes, the `openspec` gate on OpenSpec 2.3.0 included, and the
      projections conform. The behavior and code-analysis gates run in the archived head's proof.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Publish the proposal, wait for both forges' review jobs, land, publish `dev` and `main`, and read
  the protected jobs back; then retire the lane.
