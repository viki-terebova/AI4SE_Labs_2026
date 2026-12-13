# dragon-rider-store-titan-vault

**Purpose:** Stores for Couchbase (TITANVAULT = Couchbase) using the Couchbase Java client.

## Overview

- `org.dragonrider.titanvault.store` - `RelicVaultTitanVault`, `PropertyStoreTitanVault`, `EventRepositoryTitanVault`.
- `titanvault/mapper` - `FeatureTitanVaultMapper`, `PropertyTitanVaultMapper`; `TitanVaultConnection`, `TitanVaultConstants`.

See `README.md`. Tests need a running Couchbase bucket and are `@Ignore`d.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.slf4j:jcl-over-slf4j`, `ch.qos.logback:logback-classic`, `com.couchbase.client:java-client`, `junit:junit` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-titan-vault`.

## Other files

- `README.md` - Readme / documentation - "dragon-rider-store-titan-vault".

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
