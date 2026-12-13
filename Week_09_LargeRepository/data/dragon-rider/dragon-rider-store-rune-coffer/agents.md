# dragon-rider-store-rune-coffer

**Purpose:** Generic stores on top of the JCache API (RUNECOFFER = JSR-107 / `javax.cache`).
Works with any JCache provider; the Ignite and Hazelcast modules only add provider-specific setup.

## Overview

- `org.dragonrider.store.RelicVaultRuneCoffer`, `org.dragonrider.store.PropertyStoreRuneCoffer` - generic JCache stores.
- `org.dragonrider.cache.DragonRiderRuneCofferManager` - `DRAGONRIDERCacheManager` over JCache.

Tests use the JSR-107 reference implementation, Ehcache 3 and Hazelcast (test scope).
Used by `dragon-rider-store-ember-forge`, `dragon-rider-store-storm-forge`, `dragon-rider-herald-hall`.


Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `javax.cache:cache-api`, `org.jsr107.ri:cache-ri-impl` (test), `org.ehcache:ehcache` (test), `com.hazelcast:hazelcast` (test), `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.fusesource.jansi:jansi`

Used by: [`dragon-rider-herald-hall`](../dragon-rider-herald-hall/agents.md) (compile), [`dragon-rider-store-ember-forge`](../dragon-rider-store-ember-forge/agents.md) (compile), [`dragon-rider-store-storm-forge`](../dragon-rider-store-storm-forge/agents.md) (compile)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-rune-coffer`.

## Other files

- `.gitignore` - Git ignore rules.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
