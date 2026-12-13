# dragon-rider-strategy-oracle-brew

**Purpose:** A flipping strategy (ORACLEBREW = Drools) that delegates the toggle decision to
Drools rules, so business rules decide whether a feature is enabled.

## Overview

- `org.dragonrider.oraclebrew.DragonRiderOracleBrewToggleDoctrine` - extends core `RevolvingDoctrine`; configured with a KIE base/session name.
- `DragonRiderOracleBrewService` - singleton holding the Drools session; `DragonRiderOracleBrewRequest` - fact wrapping the `ToggleContext`.

Test resources: `META-INF/kmodule.xml`, `dragon-riderOracleBrewSample.drl` (sample rules), `dragon-rider-drl.xml`, `dragon-rider-kbase.xml`.
Run: `mvn -pl dragon-rider-strategy-oracle-brew -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)

External libraries: `org.drools:drools-core`, `org.drools:drools-compiler`, `junit:junit` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-strategy-oracle-brew`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
