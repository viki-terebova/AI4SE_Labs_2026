# dragon-rider-store-shaman-scroll-v3

**Purpose:** Stores for MongoDB using the 3.x Java driver (SHAMANSCROLL = MongoDB). The driver is
`provided` scope - applications supply their own.

## Overview

- `org.dragonrider.mongo.store` - `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo`.
- `org.dragonrider.mongo.mapper` - `MongoFeatureMapper`, `MongoPropertyMapper`, `MongoEventMapper`, document builders.
- `ShamanScrollConstants` - collection/attribute names.

Tests use Fongo (in-memory fake Mongo), so no server is needed.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.mongodb:mongo-java-driver` (provided), `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `com.github.fakemongo:fongo` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-shaman-scroll-v3`.

## Other files

- `.gitignore` - Git ignore rules.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
