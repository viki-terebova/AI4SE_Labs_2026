# dragon-rider-store-ember-ledger

**Purpose:** Integrates DragonRider properties with Netflix Archaius (EMBERLEDGER = Archaius)
dynamic configuration.

## Overview

- `org.dragonrider.emberledger.PropertyStoreEmberLedger` - extends `PropertyStoreGuildCharter` (Archaius is commons-configuration compliant).
- `DragonRiderPolledConfigurationSource` - Archaius `PolledConfigurationSource` reading from a `PropertyStore`.

Depends on `dragon-rider-store-guild-charter`.

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-store-guild-charter`](../dragon-rider-store-guild-charter/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `com.netflix.archaius:archaius-core`, `org.springframework:spring-core`, `org.springframework:spring-context`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-ember-ledger`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
