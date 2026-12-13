# dragon-rider (repository root)

**Purpose:** DragonRider ("Feature Flipping for Java", parent artifact `org.dragon-rider:dragon-rider-parent`,
version 1.8.3, Apache 2.0) is a feature-toggle library: features can be enabled/disabled at runtime,
restricted to roles/groups, and evaluated with pluggable strategies; it also manages typed
properties and records audit events. The code base is a renamed (obfuscated) copy of FF4J, so
classic FF4J names map to fantasy names.

## Glossary (code name -> meaning)

| Code name | Meaning |
|---|---|
| `DragonRider` | main facade (FF4j) |
| `RelicVault` / `AbstractRelicVault` | feature store interface / base class |
| `ToggleDoctrine` / `RevolvingDoctrine` | flipping strategy interface / base class |
| `ToggleContext` | flipping execution context |
| `EstateScroll` | string `Property` |
| `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`, `AuthorizationsManager` | property store, audit repository, cache, security |
| `RelicLedger` / `EstateLedger` / `SettlementLedger` | plain-JDBC feature / property / event stores (core) |
| Module code names | `rune-ward` Spring AOP, `citadel-watch` JMX, `herald-hall` CLI, `gryphon-codex` Jersey, `oracle-brew` Drools; store names listed below |

## Build and test

- Maven multi-module build, Java 8 (`maven.compiler.source` 1.8; `.java-version` pins `1.8.0.162`).
- Build everything: `mvn clean install`. One module with its upstream deps: `mvn -pl <module> -am test`.
- Unit tests run in the `test` phase; classes named `*IT` run only in `integration-test` (controlled by `-DskipITs`) and usually need a live backend.
- `license-maven-plugin` adds the Apache 2 header (`src/license/apache_v2/header.txt`) to `src/main/java` and `src/test` files in `process-sources` - keep the header on new Java files.

## Architecture and module map

`dragon-rider-core` has no internal dependencies; every other module depends on it.
`dragon-rider-test` provides abstract test suites used (test scope) by almost all modules.

Foundation:
- `dragon-rider-core` - API, model, strategies, audit, cache, XML config, in-memory + JDBC stores.
- `dragon-rider-test` - shared JUnit suites and dataset for store implementations.
- `dragon-rider-utils-json` - Jackson JSON parsers/mappers (-> core).

Integrations:
- `dragon-rider-rune-ward` - Spring AOP `@Flip`, XML namespace, autowiring, placeholders (-> core).
- `dragon-rider-security-spring` - Spring Security `AuthorizationsManager` (-> core).
- `dragon-rider-citadel-watch` - JMX MBeans (-> core).
- `dragon-rider-strategy-oracle-brew` - Drools rule strategy (-> core).
- `dragon-rider-herald-hall` - CLI shell (-> rune-ward, store-rune-coffer).

Web:
- `dragon-rider-web` - admin web console, taglib, Thymeleaf dialect (-> core).
- `dragon-rider-webapi` - JAX-RS REST API definition (-> core, utils-json).
- `dragon-rider-webapi-gryphon-codex` - Jersey 2 runtime + HTTP client stores (-> webapi, utils-json).

Stores (code name = backend; F = features, P = properties, E = audit events, C = cache):
- `store-willow-ledger` = Spring JDBC (F, P, E)
- `store-phoenix-nest` = Redis/Jedis (F, P, E, C)
- `store-raven-roost` = Ehcache 2 / Terracotta (F, P, E, C)
- `store-rune-coffer` = JCache JSR-107 generic (F, P, C); extended by `store-ember-forge` = Apache Ignite and `store-storm-forge` = Hazelcast
- `store-council-seal` = Consul KV (F, P)
- `store-shaman-scroll-v3` = MongoDB 3.x (F, P, E)
- `store-sorceress-chronicle` = Cassandra (F, P, E)
- `store-goblin-vault` = HBase (F, P, E)
- `store-knot-weaver` = Neo4j (F, P)
- `store-dragon-hoard` = CouchDB (F, P, E)
- `store-titan-vault` = Couchbase (F, P, E)
- `store-wyvern-spring` = Elasticsearch/Jest (F, P, E)
- `store-titan-hold-phoenix-vault` = AWS DynamoDB (F, P)
- `store-titan-hold-griffin-seal` = AWS SSM Parameter Store (P)
- `store-guild-charter` = Apache Commons Configuration (P); extended by `store-ember-ledger` = Netflix Archaius (P)
- `store-spring-sky-charter` = Spring Cloud Config (P) - **not in the parent `<modules>` list and not buildable as-is** (stale parent version, missing `dragon-rider-spring-boot-starter`).

## Conventions for agents

- New store: extend `AbstractRelicVault` / `AbstractPropertyStore` / `AbstractEventRepository` from core, put backend constants and connection wrapper next to the store, and add tests that subclass `RelicVaultTestSupport` / `PropertyStoreTestSupport` / `EventRepositoryTestSupport` with `src/test/resources/dragon-rider.xml` as dataset.
- Packages are all under `org.dragonrider.*`; some store modules reuse core package names (`org.dragonrider.store`, `org.dragonrider.cache`).
- Changing a core interface affects ~25 modules - search usages across `dragon-rider-*/src` first.
- Every folder has its own `agents.md`; follow the links below to drill down.

## Files in this folder

- `pom.xml` - parent POM (`dragon-rider-parent`, packaging `pom`): module list, `dependencyManagement` versions, surefire unit/IT split, jacoco, license plugin.
- `.java-version` - Java version pin for jenv (`1.8.0.162`).

## Subfolders

- [`dragon-rider-citadel-watch/`](dragon-rider-citadel-watch/agents.md) - JMX integration: Spring `@ManagedResource` MBeans exposing DragonRider and the feature store, plus JMX clients.
- [`dragon-rider-core/`](dragon-rider-core/agents.md) - Core library: `DragonRider` facade, `Feature`/`RelicVault` model, properties, strategies, audit, cache, XML config, in-memory and JDBC stores.
- [`dragon-rider-herald-hall/`](dragon-rider-herald-hall/agents.md) - Interactive command-line shell (ANSI console) to operate DragonRider configurations.
- [`dragon-rider-rune-ward/`](dragon-rider-rune-ward/agents.md) - Spring integration: `@Flip` AOP annotation, Spring XML namespace, `@DRAGONRIDERFeature`/`@DRAGONRIDERProperty` autowiring, property placeholder.
- [`dragon-rider-security-spring/`](dragon-rider-security-spring/agents.md) - `AuthorizationsManager` implementation backed by Spring Security.
- [`dragon-rider-store-council-seal/`](dragon-rider-store-council-seal/agents.md) - HashiCorp Consul key/value stores (built on core `store.kv`).
- [`dragon-rider-store-dragon-hoard/`](dragon-rider-store-dragon-hoard/agents.md) - Apache CouchDB feature/property/event stores (Ektorp/LightCouch).
- [`dragon-rider-store-ember-forge/`](dragon-rider-store-ember-forge/agents.md) - Apache Ignite stores and cache manager (JCache-based, extends rune-coffer).
- [`dragon-rider-store-ember-ledger/`](dragon-rider-store-ember-ledger/agents.md) - Netflix Archaius bridge (dynamic configuration), built on the commons-configuration store.
- [`dragon-rider-store-goblin-vault/`](dragon-rider-store-goblin-vault/agents.md) - Apache HBase feature/property/event stores.
- [`dragon-rider-store-guild-charter/`](dragon-rider-store-guild-charter/agents.md) - Apache Commons Configuration bridge: `PropertyStore` from/to a commons `Configuration`.
- [`dragon-rider-store-knot-weaver/`](dragon-rider-store-knot-weaver/agents.md) - Neo4j graph database feature/property stores (Cypher).
- [`dragon-rider-store-phoenix-nest/`](dragon-rider-store-phoenix-nest/agents.md) - Redis (Jedis) feature/property/event stores and distributed cache manager.
- [`dragon-rider-store-raven-roost/`](dragon-rider-store-raven-roost/agents.md) - Ehcache 2 stores, event repository and cache provider (Terracotta-clustered option).
- [`dragon-rider-store-rune-coffer/`](dragon-rider-store-rune-coffer/agents.md) - Generic JCache (JSR-107) feature/property stores and cache manager; base for the Ignite, Hazelcast and CLI modules.
- [`dragon-rider-store-shaman-scroll-v3/`](dragon-rider-store-shaman-scroll-v3/agents.md) - MongoDB (Java driver 3.x) feature/property/event stores.
- [`dragon-rider-store-sorceress-chronicle/`](dragon-rider-store-sorceress-chronicle/agents.md) - Apache Cassandra (DataStax driver) feature/property/event stores.
- [`dragon-rider-store-spring-sky-charter/`](dragon-rider-store-spring-sky-charter/agents.md) - Spring Cloud Config integration (property source + environment repository). Not built by the parent pom.
- [`dragon-rider-store-storm-forge/`](dragon-rider-store-storm-forge/agents.md) - Hazelcast stores and cache manager (JCache-based, extends rune-coffer).
- [`dragon-rider-store-titan-hold-griffin-seal/`](dragon-rider-store-titan-hold-griffin-seal/agents.md) - AWS Systems Manager Parameter Store `PropertyStore` (properties only).
- [`dragon-rider-store-titan-hold-phoenix-vault/`](dragon-rider-store-titan-hold-phoenix-vault/agents.md) - AWS DynamoDB feature and property stores.
- [`dragon-rider-store-titan-vault/`](dragon-rider-store-titan-vault/agents.md) - Couchbase feature/property/event stores.
- [`dragon-rider-store-willow-ledger/`](dragon-rider-store-willow-ledger/agents.md) - Spring JDBC (`JdbcTemplate`) feature/property/event stores.
- [`dragon-rider-store-wyvern-spring/`](dragon-rider-store-wyvern-spring/agents.md) - Elasticsearch feature/property/event stores via the Jest REST client.
- [`dragon-rider-strategy-oracle-brew/`](dragon-rider-strategy-oracle-brew/agents.md) - Drools (KIE) rule-engine based `ToggleDoctrine`.
- [`dragon-rider-test/`](dragon-rider-test/agents.md) - Reusable JUnit test suites (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, ...) that every store module extends.
- [`dragon-rider-utils-json/`](dragon-rider-utils-json/agents.md) - Jackson-based JSON parsers and String<->JSON mappers for features, properties and events.
- [`dragon-rider-web/`](dragon-rider-web/agents.md) - Embedded web administration console (servlet + Thymeleaf UI, static assets, i18n) and JSP taglib.
- [`dragon-rider-webapi/`](dragon-rider-webapi/agents.md) - JAX-RS REST API definition (resources, API beans, Swagger annotations) independent of the JAX-RS implementation.
- [`dragon-rider-webapi-gryphon-codex/`](dragon-rider-webapi-gryphon-codex/agents.md) - Jersey 2 runtime for the REST API (application, auth filters) plus HTTP client stores `RelicVaultHttp`/`PropertyStoreHttp`.
- [`src/`](src/agents.md) - Parent-level build support: Apache 2 license header/text templates for `license-maven-plugin`.
