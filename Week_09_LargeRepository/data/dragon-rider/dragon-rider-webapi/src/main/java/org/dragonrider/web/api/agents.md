# dragon-rider-webapi/src/main/java/org/dragonrider/web/api

**Purpose:** Implementation of REST API using Jersey.

Module: `dragon-rider-webapi` | Source set: `main` | Java package: `org.dragonrider.web.api`

## Key Java files

- `DragonRiderJacksonMapper.java` - class extends `DragonRiderCustomObjectMapper`; implements `ContextResolver` - Customize serializer. [annotated @Provider]
- `DragonRiderSwaggerConfiguration.java` - class - Swagger configuration is shared between different JAXRS implementations.

## Subfolders

- [`resources/`](resources/agents.md) - REST Resources of the API
- [`security/`](security/agents.md) - Work with security.
