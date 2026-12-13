# dragon-rider-utils-json

**Purpose:** JSON (de)serialization helpers built on Jackson, used by the REST API and by stores
that persist entities as JSON documents/strings.

## Overview

- `org.dragonrider.utils.json` - `FeatureJsonParser`, `PropertyJsonParser`, `EventJsonParser` (JSON -> beans) and `DragonRiderCustomObjectMapper` (configured Jackson `ObjectMapper`, extended by the webapi `DragonRiderJacksonMapper`).
- `org.dragonrider.utils.mapping` - `JsonStringFeatureMapper`, `JsonStringPropertyMapper`, `JsonStringEventMapper`: core `Mapper` implementations converting to/from JSON strings (used by key/value stores such as Redis, Ehcache, Consul).

Tests: 4 JUnit classes, fixture `src/test/resources/test-dragon-rider-parser.xml`.
Run: `mvn -pl dragon-rider-utils-json -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `com.fasterxml.jackson.core:jackson-databind`, `junit:junit` (test)

Used by: [`dragon-rider-store-council-seal`](../dragon-rider-store-council-seal/agents.md) (compile), [`dragon-rider-store-dragon-hoard`](../dragon-rider-store-dragon-hoard/agents.md) (compile), [`dragon-rider-store-goblin-vault`](../dragon-rider-store-goblin-vault/agents.md) (compile), [`dragon-rider-store-knot-weaver`](../dragon-rider-store-knot-weaver/agents.md) (compile), [`dragon-rider-store-phoenix-nest`](../dragon-rider-store-phoenix-nest/agents.md) (compile), [`dragon-rider-store-raven-roost`](../dragon-rider-store-raven-roost/agents.md) (compile), [`dragon-rider-store-sorceress-chronicle`](../dragon-rider-store-sorceress-chronicle/agents.md) (compile), [`dragon-rider-store-spring-sky-charter`](../dragon-rider-store-spring-sky-charter/agents.md) (compile), [`dragon-rider-store-titan-hold-phoenix-vault`](../dragon-rider-store-titan-hold-phoenix-vault/agents.md) (compile), [`dragon-rider-store-titan-vault`](../dragon-rider-store-titan-vault/agents.md) (compile), [`dragon-rider-webapi`](../dragon-rider-webapi/agents.md) (compile), [`dragon-rider-webapi-gryphon-codex`](../dragon-rider-webapi-gryphon-codex/agents.md) (compile)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-utils-json`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
