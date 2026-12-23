# Tasks

## 1. Images

- [ ] 1.1 Record Redis 8.12.2 and RabbitMQ 4.4.2 in
      `system/supply-chain/firecrawl-provenance.json` and pin their digests in
      `system/projections/firecrawl-isolated-compose.yaml`. Done when the unit test that compares the two
      files passes and each local identity equals the registry's configuration digest.
- [ ] 1.2 Run `web-ingest validate-workloads` on the new images. Done when it writes an evidence record
      with the status `passed` and the engine holds no resource of the project.

## 2. Records and checks

- [ ] 2.1 Record the move in `CHANGELOG.md` under `[Unreleased]`. Done when the documentation check
      passes.
- [ ] 2.2 Run each command of the `check` task on the lane head. Done when every one exits 0.
