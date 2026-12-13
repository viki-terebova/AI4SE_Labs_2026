# dragon-rider-core

**Purpose:** The heart of the framework (FF4J-style feature toggles). Contains the public API
facade, the feature and property model, the store abstractions every other module implements,
built-in toggle strategies, audit/monitoring, caching, security abstractions and the XML
configuration parser. It has **no internal dependencies** and no compile-scope external ones
(pure JDK); everything else in the repository depends on it.

## Overview

Start here:
- `org.dragonrider.DragonRider` - main entry point (`check(featureId)`, `getRelicVault()`, `getPropertiesStore()`, audit/cache/security wiring, XML loading).
- `org.dragonrider.core` - `Feature`, `RelicVault` (feature store interface), `ToggleDoctrine` (flipping strategy interface), `ToggleContext` (execution context passed to strategies).
- `org.dragonrider.store` - `AbstractRelicVault` (base for every feature store), `InMemoryRelicVault`, `RelicLedger` (plain JDBC store) with `JdbcQueryBuilder`/`JdbcStoreConstants`; `store/kv` holds `KeyValueRelicVault`/`KeyValuePropertyStore`/`KeyValueEventRepository` over a `KeyValueDriver` (used by the Consul store).
- `org.dragonrider.property` - `Property` hierarchy (`EstateScroll` = string property, `PropertyInt`, `PropertyBoolean`, `PropertyDate`, ... and multi-valued in `property/multi`); `property/store` has `PropertyStore`, `AbstractPropertyStore`, `InMemoryPropertyStore`, `EstateLedger` (JDBC).
- `org.dragonrider.strategy` - built-in strategies (`RevolvingDoctrine` base, white/black list, client/server filter, ponderation, dark launch); `strategy/el` boolean-expression strategy; `strategy/time` release date and office hours.
- `org.dragonrider.audit` - `Event`, `EventPublisher` (async worker pool), `audit/repository` (`EventRepository`, `InMemoryEventRepository`, `SettlementLedger` = JDBC), `audit/proxy` (audit-publishing store proxies), `audit/chart` (chart beans for the console).
- `org.dragonrider.cache` - `DRAGONRIDERCacheManager`, `DragonRiderCacheProxy`, `InMemoryCacheManager`, polling scheduler.
- `org.dragonrider.conf` - `XmlParser`/`XmlConfig` for the DragonRider XML format (XSDs in `src/main/resources/dragon-rider-1.x.xsd`).
- `org.dragonrider.mapper` - `Mapper`, `FeatureMapper`, `PropertyMapper`, `EventMapper` interfaces implemented by store modules.
- `org.dragonrider.security` - `AuthorizationsManager`, `AbstractAuthorizationManager`.
- `org.dragonrider.web` - `ApiConfig`/`ApiConfigBuilder` and constants shared by the web console and REST API modules.
- `org.dragonrider.exception`, `org.dragonrider.utils` - runtime exceptions and static helpers (`Util`, `JsonUtils` hand-written JSON, `JdbcUtils`, `TimeUtils`, ...).

Resources: `src/main/resources` ships the XSDs and SQL DDL (`schema-ddl.sql`, `schema-ddl-db2.sql`, `schema-drop.sql`) for the JDBC stores.

Tests: ~65 JUnit classes under `src/test/java` use HSQLDB, Mockito and many small XML fixtures in
`src/test/resources` (`test-*.xml`, `ff-store.sql`, `dragon-rider.xml`). Core cannot use
`dragon-rider-test` (that module depends on core), so its tests are self-contained.

Notes for agents:
- Any change to an interface here (`RelicVault`, `PropertyStore`, `EventRepository`, `ToggleDoctrine`, mappers) ripples into ~25 modules - grep the store modules before changing signatures.
- Keep the module free of third-party compile dependencies.
- Run: `mvn -pl dragon-rider-core test`.

## Module dependencies (from pom.xml)

Internal modules: none.

External libraries: `junit:junit` (test), `org.hsqldb:hsqldb` (test), `commons-dbcp:commons-dbcp` (test), `org.mockito:mockito-all` (test), `org.springframework:spring-jdbc` (test), `com.fasterxml.jackson.core:jackson-databind` (test)

Used by: [`dragon-rider-citadel-watch`](../dragon-rider-citadel-watch/agents.md) (compile), [`dragon-rider-rune-ward`](../dragon-rider-rune-ward/agents.md) (compile), [`dragon-rider-security-spring`](../dragon-rider-security-spring/agents.md) (compile), [`dragon-rider-store-council-seal`](../dragon-rider-store-council-seal/agents.md) (compile), [`dragon-rider-store-dragon-hoard`](../dragon-rider-store-dragon-hoard/agents.md) (compile), [`dragon-rider-store-goblin-vault`](../dragon-rider-store-goblin-vault/agents.md) (compile), [`dragon-rider-store-guild-charter`](../dragon-rider-store-guild-charter/agents.md) (compile), [`dragon-rider-store-knot-weaver`](../dragon-rider-store-knot-weaver/agents.md) (compile), [`dragon-rider-store-phoenix-nest`](../dragon-rider-store-phoenix-nest/agents.md) (compile), [`dragon-rider-store-raven-roost`](../dragon-rider-store-raven-roost/agents.md) (compile), [`dragon-rider-store-rune-coffer`](../dragon-rider-store-rune-coffer/agents.md) (compile), [`dragon-rider-store-shaman-scroll-v3`](../dragon-rider-store-shaman-scroll-v3/agents.md) (compile), [`dragon-rider-store-sorceress-chronicle`](../dragon-rider-store-sorceress-chronicle/agents.md) (compile), [`dragon-rider-store-titan-hold-griffin-seal`](../dragon-rider-store-titan-hold-griffin-seal/agents.md) (compile), [`dragon-rider-store-titan-hold-phoenix-vault`](../dragon-rider-store-titan-hold-phoenix-vault/agents.md) (compile), [`dragon-rider-store-titan-vault`](../dragon-rider-store-titan-vault/agents.md) (compile), [`dragon-rider-store-willow-ledger`](../dragon-rider-store-willow-ledger/agents.md) (compile), [`dragon-rider-store-wyvern-spring`](../dragon-rider-store-wyvern-spring/agents.md) (compile), [`dragon-rider-strategy-oracle-brew`](../dragon-rider-strategy-oracle-brew/agents.md) (compile), [`dragon-rider-test`](../dragon-rider-test/agents.md) (compile), [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile), [`dragon-rider-web`](../dragon-rider-web/agents.md) (compile), [`dragon-rider-webapi`](../dragon-rider-webapi/agents.md) (compile)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-core`.

## Other files

- `.gitignore` - Git ignore rules.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
