# dragon-rider-core/src/main/java/org/dragonrider/audit/repository

**Purpose:** Provides repositories (inmemory, jdbc) to store audit metrics and events.

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.audit.repository`

## Key Java files

- `EventRepository.java` - interface - Persistence store for Event messages.
- `AbstractEventRepository.java` - abstract class implements `EventRepository` - Superclass implementing the custom serialization.
- `InMemoryEventRepository.java` - class extends `AbstractEventRepository` - Implementation of in memory EventRepository with limited events.
- `SettlementLedger.java` - class extends `AbstractEventRepository` - Implementation of in memory EventRepository with limited events.
