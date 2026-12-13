# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/filter

**Purpose:** Package `org.dragonrider.web.api.filter`: 4 Java types (ApiKey, ApiKeyValidatorFilter, JerseyApplicationEventListener, JerseyRequestEventListener).

Module: `dragon-rider-webapi-gryphon-codex` | Source set: `main` | Java package: `org.dragonrider.web.api.filter`

## Key Java files

- `ApiKey.java` - class - POJO use to valid identies.
- `ApiKeyValidatorFilter.java` - class implements `ContainerRequestFilter` - Filter request if not identified by API Key.
- `JerseyApplicationEventListener.java` - class implements `ApplicationEventListener` - Logger for operations performed on the Jersey Application. [annotated @Provider]
- `JerseyRequestEventListener.java` - class implements `RequestEventListener` - Event Listener for each request. [annotated @Provider]
