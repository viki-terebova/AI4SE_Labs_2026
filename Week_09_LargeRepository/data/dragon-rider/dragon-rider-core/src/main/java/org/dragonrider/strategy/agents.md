# dragon-rider-core/src/main/java/org/dragonrider/strategy

**Purpose:** Provides ad-hoc flipping strategies for business and infrastructure Toggles.

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.strategy`

## Key Java files

- `BlackListStrategy.java` - class extends `ClientFilterStrategy` - BLOCK acces for defined list of Clients.
- `ClientFilterStrategy.java` - class extends `RevolvingDoctrine` - This strategy will check hostName and flipped only if it's contained in expected list.
- `DarkLaunchStrategy.java` - class extends `PonderationStrategy` - The Dark Launch devops pattern is the capacity for a system to enable a new feature for a subset of incoming requests and measure if the new feature...
- `PonderationStrategy.java` - class extends `RevolvingDoctrine`; implements `Serializable` - This strategy will flip feature as soon as the release date is reached.
- `RevolvingDoctrine.java` - abstract class implements `ToggleDoctrine` - Super class for ToggleDoctrine implementation with utilities.
- `ServerFilterStrategy.java` - class extends `RevolvingDoctrine` - This strategy will check hostName and flipped only if it's contained in expected list.
- `WhiteListStrategy.java` - class extends `ClientFilterStrategy` - OPEN ACCES to listed client hostname.

## Subfolders

- [`el/`](el/agents.md) - Provides a flipping strategy with a expression language analyzer (Boole Algebra).
- [`time/`](time/agents.md) - Provides flipping strategies time-oriented (ReleaseDate, OfficeHours..)
