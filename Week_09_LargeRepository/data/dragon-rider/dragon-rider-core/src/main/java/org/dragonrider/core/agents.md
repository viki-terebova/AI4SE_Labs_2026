# dragon-rider-core/src/main/java/org/dragonrider/core

**Purpose:** Provides core classes and beans (as Feature, RelicVault) to implement feature toggle.

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.core`

## Key Java files

- `RelicVault.java` - interface - Repository to persist Feature(s)
- `ToggleDoctrine.java` - interface extends `Serializable` - Each feature should implement the flipping strategy.
- `Feature.java` - class implements `Serializable` - Represents a feature flag identified by an unique identifier.
- `ToggleContext.java` - class - Pojo holding an execution context to perform ToggleDoctrine evaluations.
