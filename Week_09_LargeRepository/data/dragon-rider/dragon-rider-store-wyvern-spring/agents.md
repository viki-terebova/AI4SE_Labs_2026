# dragon-rider-store-wyvern-spring

**Purpose:** Stores for Elasticsearch (WYVERNSPRING = Elasticsearch) using the Jest HTTP client
and Gson.

## Overview

- `org.dragonrider.wyvernspring.store` - `RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring`, `EventRepositoryWyvernSpring`.
- `WyvernSpringConnection` (+ `WyvernSpringConnectionMode`), `WyvernSpringQueryBuilder` (Jest queries), Gson `FeatureConverter`/`PropertyConverter`, constants.

Test resources: `es.properties`, `dragon-rider.xml`; tests need a running Elasticsearch and are `@Ignore`d.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.elasticsearch:elasticsearch`, `io.searchbox:jest`, `org.apache.httpcomponents:httpclient`, `com.google.code.gson:gson`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.springframework.data:spring-data-elasticsearch` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-wyvern-spring`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
