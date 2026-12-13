# dragon-rider-security-spring

**Purpose:** Plugs Spring Security into DragonRider's permission model: features restricted to
roles are only enabled when the current Spring Security principal holds one of those roles.

## Overview

- `org.dragonrider.security.SpringSecurityAuthorisationManager` - extends core `AbstractAuthorizationManager`; reads roles from the Spring `SecurityContextHolder`.

Tests (2) with `applicationContext-dragon-rider-security.xml` and `test-dragon-rider-security-spring.xml`.
Run: `mvn -pl dragon-rider-security-spring -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)

External libraries: `org.springframework:spring-context`, `org.springframework.security:spring-security-core`, `org.springframework.security:spring-security-web`, `org.springframework.security:spring-security-config`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-security-spring`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
