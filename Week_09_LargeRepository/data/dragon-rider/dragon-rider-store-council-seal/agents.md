# dragon-rider-store-council-seal

**Purpose:** Feature and property stores backed by the Consul key/value store (COUNCILSEAL =
Consul), implemented on core's generic key/value layer.

## Overview

- `org.dragonrider.councilseal.CouncilSealConnection` - implements core `KeyValueDriver` with the orbitz `consul-client`.
- `councilseal/store` - `RelicVaultCouncilSeal` (extends `KeyValueRelicVault`), `PropertyStoreCouncilSeal` (extends `KeyValuePropertyStore`).
- `CouncilSealConstants` - key names.

Tests: `*EmbeddedTest` (via `embedded-consul`) and `*TestIT` (live Consul) are all currently `@Ignore`d.

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `com.orbitz.consul:consul-client`, `com.fasterxml.jackson.core:jackson-annotations`, `com.fasterxml.jackson.core:jackson-core`, `com.fasterxml.jackson.core:jackson-databind`, `com.fasterxml.jackson.datatype:jackson-datatype-guava`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `com.pszymczyk.consul:embedded-consul` (test), `org.fusesource.jansi:jansi`

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-council-seal`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
