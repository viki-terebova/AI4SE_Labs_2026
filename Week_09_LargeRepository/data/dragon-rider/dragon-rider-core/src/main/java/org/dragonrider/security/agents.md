# dragon-rider-core/src/main/java/org/dragonrider/security

**Purpose:** Provides definitions for security (permissions) in Feature Toggle

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.security`

## Key Java files

- `AuthorizationsManager.java` - interface - Allow flipping only if user is allowed to do so.
- `AbstractAuthorizationManager.java` - abstract class implements `AuthorizationsManager` - Super class implementing util functions such as serialization.
