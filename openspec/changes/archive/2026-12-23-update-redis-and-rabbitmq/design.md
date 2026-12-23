# Design

## Context

See [proposal.md](proposal.md). Compose references each image by the digest that the provenance record
holds, with `pull_policy: never`, and every run compares each local image identity and platform with
that record before it starts anything. A unit test compares the two files.

## Goals / Non-Goals

**Goals:**

- Run Redis and RabbitMQ on their newest stable releases, proved by the full runtime acceptance.

**Non-Goals:**

- Moving the other three images, or changing a workload, a limit or a port.

## Decisions

1. **Redis moves to 8.12.2, not only to 8.10.5.** The repository takes the newest stable release. 8.12.2
   carries the fix of 8.10.5, and its line has been generally available since 8.12.0. The topology uses
   Redis as an in-memory store without persistence, so no data has to move between versions. If the
   acceptance fails on 8.12.2, the Change takes 8.10.5 instead.
2. **RabbitMQ moves to 4.4.2,** a patch release of the pinned 4.4 line.
3. **Each image is pinned by its index digest.** The local identity is recorded only after it equals the
   configuration digest that the registry's `linux/arm64` manifest names.
4. **The acceptance is `web-ingest validate-workloads`.** It drives the static, browser and crawl
   workloads, the loopback refusal and the failed-run teardown, and writes its record only when every
   check passes.

## Risks / Trade-offs

- [Redis 8.12 changes behavior that Firecrawl relies on] → the acceptance drives the API's queue through
  the browser and crawl workloads; a failure takes the fallback of decision 1.
- [A run leaves a container, volume, network or listener] → the command fails unless none remains, and
  the engine is read again after it.

## Migration Plan

Pull the reviewed digests, run the acceptance, commit the two pins with its record, prove and publish.
To roll back, revert the commit and pull the earlier digests.
