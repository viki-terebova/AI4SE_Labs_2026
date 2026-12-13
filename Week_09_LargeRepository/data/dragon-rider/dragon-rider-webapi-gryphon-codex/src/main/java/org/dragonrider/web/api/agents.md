# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api

**Purpose:** Implementation of REST API using Jersey 2x

Module: `dragon-rider-webapi-gryphon-codex` | Source set: `main` | Java package: `org.dragonrider.web.api`

## Key Java files

- `DragonRiderApiApplicationGryphonCodex.java` - abstract class extends `ResourceConfig` - Parent class to provide DRAGONRIDER REST API using GryphonCodex.

Tests for this package: `../../../../../../test/java/org/dragonrider/web/api`.

## Subfolders

- [`filter/`](filter/agents.md) - Package `org.dragonrider.web.api.filter`: 4 Java types (ApiKey, ApiKeyValidatorFilter, JerseyApplicationEventListener, JerseyRequestEventListener).
- [`security/`](security/agents.md) - Package `org.dragonrider.web.api.security`: 3 Java types (DRAGONRIDERSecurityContextAuthenticationManager, DragonRiderAuthenticationFilter...
- [`utils/`](utils/agents.md) - Package `org.dragonrider.web.api.utils`: 1 Java type (ClientHttpUtils).
