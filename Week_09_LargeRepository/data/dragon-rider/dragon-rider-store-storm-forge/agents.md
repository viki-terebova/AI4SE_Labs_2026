# dragon-rider-store-storm-forge

**Purpose:** Feature/property store and cache for Hazelcast (STORMFORGE = Hazelcast), built on
`dragon-rider-store-rune-coffer`.

## Overview

- `org.dragonrider.stormforge.store` - `RelicVaultStormForge`, `PropertyStoreStormForge`.
- `org.dragonrider.stormforge.CacheManagerStormForge` - extends `DragonRiderRuneCofferManager`.

Test resources: `storm-forge-config.xml` (Hazelcast config), `dragon-rider.xml`. Tests start an embedded Hazelcast member.

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-store-rune-coffer`](../dragon-rider-store-rune-coffer/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `com.hazelcast:hazelcast`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.fusesource.jansi:jansi`

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-storm-forge`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
