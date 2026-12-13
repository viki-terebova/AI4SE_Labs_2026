# dragon-rider-webapi

**Purpose:** Implementation-neutral REST API (JAX-RS + Swagger annotations) exposing features,
groups, properties, the store and monitoring over HTTP/JSON. A concrete runtime is provided by
`dragon-rider-webapi-gryphon-codex` (Jersey 2).

## Overview

- `org.dragonrider.web.api.resources` - `AbstractResource` base and JAX-RS resources: `DragonRiderResource` (`/dragonrider`), `RelicVaultResource` (`/dragonrider/store`), `FeatureResource` (`/dragonrider/store/features/{uid}`), `GroupResource`, `PropertyResource` / property store resources, `MonitoringResource` (`/dragonrider/monitoring`), `RuntimeExceptionMapper`.
- `resources/domain` - API beans (DTOs) such as `FeatureApiBean`, `PropertyApiBean`, `GroupApiBean`, `DragonRiderStatusApiBean`, chart beans.
- `org.dragonrider.web.api` - `DragonRiderJacksonMapper` (Jackson `ContextResolver`), `DragonRiderSwaggerConfiguration`.
- `org.dragonrider.web.api.security` - `DragonRiderSecurityContext` and holder.

Depends on `dragon-rider-core` and `dragon-rider-utils-json`. No tests here - API behaviour is tested in `dragon-rider-webapi-gryphon-codex`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)

External libraries: `javax.ws.rs:jsr311-api`, `io.swagger:swagger-annotations`, `io.swagger:swagger-jaxrs`, `com.fasterxml.jackson.core:jackson-annotations`, `javax.annotation:jsr250-api`, `junit:junit` (test)

Used by: [`dragon-rider-webapi-gryphon-codex`](../dragon-rider-webapi-gryphon-codex/agents.md) (compile)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-webapi`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
