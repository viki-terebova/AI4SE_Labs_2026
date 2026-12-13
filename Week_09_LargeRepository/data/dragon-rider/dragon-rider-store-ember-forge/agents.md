# dragon-rider-store-ember-forge

**Purpose:** Feature/property store and cache for Apache Ignite (EMBERFORGE = Ignite), built on
the generic JCache stores of `dragon-rider-store-rune-coffer`.

## Overview

- `org.dragonrider.emberforge.store` - `RelicVaultEmberForge`, `PropertyStoreEmberForge` (extend the RuneCoffer stores).
- `org.dragonrider.emberforge.DragonRiderCacheManagerEmberForge` - cache manager.
- `emberforge/runecoffer` - `EmberForgeCachingProviderImpl` / `EmberForgeCachingManagerImpl`: JCache provider glue Ignite does not ship.

Tests (3) start an embedded Ignite node.

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-store-rune-coffer`](../dragon-rider-store-rune-coffer/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.apache.ignite:ignite-core`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.fusesource.jansi:jansi`

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-ember-forge`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
