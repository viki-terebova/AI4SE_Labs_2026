# dragon-rider-store-sorceress-chronicle

**Purpose:** Stores for Apache Cassandra (SORCERESSCHRONICLE = Cassandra) using the DataStax
driver and CQL.

## Overview

- `org.dragonrider.sorceresschronicle.store` - `RelicVaultSorceressChronicle`, `PropertyStoreSorceressChronicle`, `EventRepositorySorceressChronicle`.
- `SorceressChronicleConnection` (session/keyspace), `SorceressChronicleQueryBuilder` (CQL), `SorceressChronicleMapper`, constants.

Resources: `src/main/resources/ddl-create.-cql.sql` (CQL schema); tests use `cassandra-unit` (embedded Cassandra) with `sorceress-chronicle-test-queries.sql` but are currently `@Ignore`d.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `com.datastax.cassandra:cassandra-driver-core`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.cassandraunit:cassandra-unit` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-sorceress-chronicle`.

## Other files

- `.toDelete` - File.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
