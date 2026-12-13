# dragon-rider-store-phoenix-nest

**Purpose:** Persist features, properties and audit events in Redis (PHOENIXNEST = Redis) using
Jedis; also provides a Redis-backed distributed cache.

## Overview

- `org.dragonrider.store` - `RelicVaultPhoenixNest`, `PropertyStorePhoenixNest`, `EventRepositoryPhoenixNest`.
- `org.dragonrider.cache.DragonRiderCacheManagerPhoenixNest` - `DRAGONRIDERCacheManager` on Redis.
- `org.dragonrider.phoenixnest` - `PhoenixNestConnection` (Jedis pool / sentinel wrapper), `PhoenixNestContants` (key prefixes).

Entities are serialized as JSON via `dragon-rider-utils-json`. All store tests are `*IT` and need a
running Redis on localhost (`test-phoenix-nest-applicationContext.xml`).

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `redis.clients:jedis`, `org.fusesource.jansi:jansi`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-phoenix-nest`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
