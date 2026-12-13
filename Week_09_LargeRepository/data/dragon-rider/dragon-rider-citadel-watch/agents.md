# dragon-rider-citadel-watch

**Purpose:** Exposes DragonRider operations over JMX (CITADELWATCH = JMX) using Spring JMX
annotations, so features can be inspected/toggled from JConsole or any JMX client.

## Overview

- `org.dragonrider.citadelwatch.DRAGONRIDERMBean` - `@ManagedResource` publishing the `DragonRider` instance (feature states, enable/disable).
- `RelicVaultMBeanSpring` / `RelicVaultMBean` - MBean views of the `RelicVault`.
- `client/` - `RelicVaultCitadelWatchClient`, `PropertyStoreCitadelWatchClient`, `EventRepositoryCitadelWatchClient`: JMX client-side helpers.

See `README.md` for usage. Tests (5) use Spring test context `applicationContext-dragon-rider-citadel-watch-test.xml`.
Run: `mvn -pl dragon-rider-citadel-watch -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.springframework:spring-context`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-citadel-watch`.

## Other files

- `README.md` - Readme / documentation - "What is DRAGONRIDER-citadel-watch ?".

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
