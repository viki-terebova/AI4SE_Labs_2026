# dragon-rider-store-guild-charter

**Purpose:** Bridges DragonRider properties with Apache Commons Configuration
(GUILDCHARTER = commons-configuration), in both directions.

## Overview

- `org.dragonrider.commonsconf.PropertyStoreGuildCharter` - `PropertyStore` reading/writing a commons `Configuration`.
- `org.dragonrider.commonsconf.DragonCharter` - commons `AbstractConfiguration` view over a DragonRider `PropertyStore`.

Test resources: `application.properties`, `dragon-rider-configuration.xml`, `dragon-rider-properties.xml`.
Used by `dragon-rider-store-ember-ledger`.

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `commons-configuration:commons-configuration`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.springframework:spring-test` (test)

Used by: [`dragon-rider-store-ember-ledger`](../dragon-rider-store-ember-ledger/agents.md) (compile)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-guild-charter`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
