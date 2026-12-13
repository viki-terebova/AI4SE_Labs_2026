# dragon-rider-store-willow-ledger

**Purpose:** Relational stores implemented with Spring JDBC (WILLOWLEDGER = Spring JDBC), an
alternative to the plain-JDBC stores in core. Uses the same schema (`schema-ddl.sql` in core).

## Overview

- `org.dragonrider.willowledger.store` - `TreasuryLedger` (`RelicVault`), `CustodyLedger` (`PropertyStore`), `AuditLedger` (`EventRepository`).
- `store/rowmapper` - Spring `RowMapper`s (`FeatureRowMapper`, `CustomPropertyRowMapper`, `EventRowMapper`, `RoleRowMapper`, `HitCountRowMapper`); `store/dto/HitCountDto`.

Tests (10) run on embedded HSQLDB with `ff-store.sql`, table-prefix variants (`ddl-prefix-*.sql`) and `applicationContext-jdbc-test.xml`.

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.springframework:spring-jdbc`, `org.springframework:spring-context`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.hsqldb:hsqldb` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-willow-ledger`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
