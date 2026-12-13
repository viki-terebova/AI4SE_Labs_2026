# dragon-rider-store-spring-sky-charter

**Purpose:** Spring Cloud Config integration (SPRINGSKYCHARTER = Spring Cloud Config): exposes
DragonRider properties as a Spring `PropertySource` and as a Config Server `EnvironmentRepository`,
and offers a `PropertyStore` backed by a Config Server.

## Overview

- `spring/skycharter/source` - `DragonRiderPropertySource`, `DragonRiderPropertySourceLocator`, `DragonRiderBootstrapConfiguration` (registered via `META-INF/spring.factories`).
- `spring/skycharter/store` - `DragonRiderEnvironmentRepository`, `DragonRiderPropertyStoreSpringConfig`.

Caveats for agents:
- This module is **not listed in the parent pom `<modules>`** so a root build skips it.
- Its pom still references parent version `1.6.6-SNAPSHOT` and depends on `dragon-rider-spring-boot-starter`, which does not exist in this repository - it will not build as-is.
- No tests.

## Module dependencies (from pom.xml)

Internal modules:
- `dragon-rider-spring-boot-starter` (not present in this repository) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.springframework.cloud:spring-cloud-config-server`, `junit:junit` (test), `commons-logging:commons-logging`, `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-spring-sky-charter`.

## Other files

- `.springBeans` - File.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
