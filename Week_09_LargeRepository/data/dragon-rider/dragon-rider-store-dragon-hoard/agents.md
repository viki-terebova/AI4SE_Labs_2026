# dragon-rider-store-dragon-hoard

**Purpose:** Stores for Apache CouchDB (DRAGONHOARD = CouchDB) using Ektorp and LightCouch.

## Overview

- `org.dragonrider.dragonhoard.store` - `RelicVaultDragonHoard`, `PropertyStoreDragonHoard`, `EventStoreDragonHoard`.
- `DragonHoardConnection`, `DragonHoardConstants`; `DragonHoard*View` (Ektorp repository views); `document/` CouchDB document classes (Lombok).

Tests use Testcontainers (need Docker); most are `@Ignore`d.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.lightcouch:lightcouch`, `org.projectlombok:lombok`, `commons-codec:commons-codec`, `org.ektorp:org.ektorp`, `org.ektorp:org.ektorp.spring`, `org.springframework:spring-test` (test), `junit:junit` (test), `org.mockito:mockito-all` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.testcontainers:testcontainers` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-dragon-hoard`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
