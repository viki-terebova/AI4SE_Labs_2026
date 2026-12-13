# dragon-rider-test

**Purpose:** Shared test harness. Provides abstract JUnit suites and a common dataset so that
every store/cache implementation is validated against the same behaviour. Depends on
`dragon-rider-core`; JUnit and logback are **compile**-scope here because the support classes
live in `src/main/java`. Other modules depend on it with `test` scope.

## Overview

Key classes (`src/main/java/org/dragonrider/test`):
- `store/RelicVaultTestSupport` - abstract suite (~83 tests) for any `RelicVault`; subclass and implement `initStore()`.
- `propertystore/PropertyStoreTestSupport` - abstract suite (~30 tests) for any `PropertyStore`.
- `audit/EventRepositoryTestSupport` - abstract suite (~14 tests) for any `EventRepository`.
- `cache/AbstractCacheManagerJUnitTest` - abstract suite for `DRAGONRIDERCacheManager` implementations.
- `AssertDragonRider` - fluent assertion helpers; `TestsDragonRiderConstants` - feature/group/property ids of the shared dataset.
- `security/DefaultAuthorisationManager` - simple `AuthorizationsManager` for tests.

Resources: `src/main/resources/test-dragon-rider-features.xml` (shared dataset), `logback(-test).xml`.
Its own `src/test` runs the suites against the in-memory implementations from core
(`InMemoryRelicVaultTest`, `InMemoryPropertyStoreTest`, `InMemoryEventStoreTest`, `InMemoryFeatureCache`).

Notes for agents: changing ids or counts in the dataset or assertions here affects every store
module's tests - run several store modules after editing. Run: `mvn -pl dragon-rider-test -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)

External libraries: `org.slf4j:jcl-over-slf4j`, `ch.qos.logback:logback-classic`, `junit:junit`, `org.hsqldb:hsqldb` (test), `org.mockito:mockito-all` (test), `org.springframework:spring-jdbc` (test)

Used by: [`dragon-rider-citadel-watch`](../dragon-rider-citadel-watch/agents.md) (test), [`dragon-rider-rune-ward`](../dragon-rider-rune-ward/agents.md) (test), [`dragon-rider-store-council-seal`](../dragon-rider-store-council-seal/agents.md) (test), [`dragon-rider-store-dragon-hoard`](../dragon-rider-store-dragon-hoard/agents.md) (test), [`dragon-rider-store-ember-forge`](../dragon-rider-store-ember-forge/agents.md) (test), [`dragon-rider-store-ember-ledger`](../dragon-rider-store-ember-ledger/agents.md) (test), [`dragon-rider-store-goblin-vault`](../dragon-rider-store-goblin-vault/agents.md) (test), [`dragon-rider-store-guild-charter`](../dragon-rider-store-guild-charter/agents.md) (test), [`dragon-rider-store-knot-weaver`](../dragon-rider-store-knot-weaver/agents.md) (test), [`dragon-rider-store-phoenix-nest`](../dragon-rider-store-phoenix-nest/agents.md) (test), [`dragon-rider-store-raven-roost`](../dragon-rider-store-raven-roost/agents.md) (test), [`dragon-rider-store-rune-coffer`](../dragon-rider-store-rune-coffer/agents.md) (test), [`dragon-rider-store-shaman-scroll-v3`](../dragon-rider-store-shaman-scroll-v3/agents.md) (test), [`dragon-rider-store-sorceress-chronicle`](../dragon-rider-store-sorceress-chronicle/agents.md) (test), [`dragon-rider-store-spring-sky-charter`](../dragon-rider-store-spring-sky-charter/agents.md) (test), [`dragon-rider-store-storm-forge`](../dragon-rider-store-storm-forge/agents.md) (test), [`dragon-rider-store-titan-hold-griffin-seal`](../dragon-rider-store-titan-hold-griffin-seal/agents.md) (test), [`dragon-rider-store-titan-hold-phoenix-vault`](../dragon-rider-store-titan-hold-phoenix-vault/agents.md) (test), [`dragon-rider-store-titan-vault`](../dragon-rider-store-titan-vault/agents.md) (test), [`dragon-rider-store-willow-ledger`](../dragon-rider-store-willow-ledger/agents.md) (test), [`dragon-rider-store-wyvern-spring`](../dragon-rider-store-wyvern-spring/agents.md) (test), [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (test), [`dragon-rider-webapi-gryphon-codex`](../dragon-rider-webapi-gryphon-codex/agents.md) (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-test`.

## Other files

- `.gitignore` - Git ignore rules.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
