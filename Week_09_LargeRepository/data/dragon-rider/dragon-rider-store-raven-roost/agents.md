# dragon-rider-store-raven-roost

**Purpose:** Stores, audit repository and cache-aside provider for Ehcache 2.x (RAVENROOST =
Ehcache), optionally clustered with Terracotta.

## Overview

- `org.dragonrider.store` - `RelicVaultRavenRoost`, `PropertyStoreRavenRoost`, `EventRepositoryRavenRoost`.
- `org.dragonrider.cache.FeatureCacheProviderRavenRoost` - `DRAGONRIDERCacheManager`.
- `org.dragonrider.ravenroost.DragonRiderRavenRoostWrapper` - shared cache initialization; constants class.

Test resources: `raven-roost.xml`, `tc-config.xml` (Terracotta), `test-raven-roostProvider.xml`.
`RelicVaultTerracottaTestIT` needs a running Terracotta server.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `net.sf.ehcache:ehcache`, `org.terracotta:terracotta-toolkit-runtime` (test), `org.terracotta.toolkit:terracotta-toolkit-api` (test), `org.terracotta.toolkit:terracotta-toolkit-api-internal` (test), `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-raven-roost`.

## Other files

- `.gitignore` - Git ignore rules.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
