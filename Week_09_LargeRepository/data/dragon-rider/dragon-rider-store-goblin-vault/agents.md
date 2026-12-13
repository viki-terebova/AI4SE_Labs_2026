# dragon-rider-store-goblin-vault

**Purpose:** Stores for Apache HBase (GOBLINVAULT = HBase) using `hbase-client`.

## Overview

- `org.dragonrider.goblinvault.store` - `RelicVaultGoblinVault`, `PropertyStoreGoblinVault`, `EventRepositoryGoblinVault`.
- `goblinvault/mapper` - HBase `Put`/`Result` mappers for features, properties, events.
- `GoblinVaultConnection`, `GoblinVaultConstants` (table/column family names).

See `README.MD`. Test resources include `goblin-vault-site.xml`; tests require a reachable HBase and are `@Ignore`d.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.apache.hbase:hbase-client`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-goblin-vault`.

## Other files

- `README.MD` - Readme / documentation - "GOBLINVAULT STORE".

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
