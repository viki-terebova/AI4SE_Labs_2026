# dragon-rider-store-knot-weaver

**Purpose:** Stores features, groups and properties as a graph in Neo4j (KNOTWEAVER = Neo4j).

## Overview

- `org.dragonrider.knotweaver.store` - `RelicVaultKnotWeaver`, `PropertyStoreKnotWeaver`.
- `DragonRiderKnotWeaverConstants` (Cypher queries), `DragonRiderKnotWeaverLabels` (node labels), `DragonRiderKnotWeaverRelationShips` (relationship types), `mapper/KnotWeaverMapper`.

See `README.md`. Tests use an embedded/impermanent Neo4j; `knot-weaver-queries.properties` holds test Cypher.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.neo4j:neo4j`, `org.neo4j:neo4j-io` (test), `org.neo4j:neo4j-kernel` (test), `org.springframework:spring-test` (test), `org.hamcrest:hamcrest-all` (test), `junit:junit` (test), `org.mockito:mockito-all` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-knot-weaver`.

## Other files

- `README.md` - Readme / documentation - "Queries KnotWeaver".

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
