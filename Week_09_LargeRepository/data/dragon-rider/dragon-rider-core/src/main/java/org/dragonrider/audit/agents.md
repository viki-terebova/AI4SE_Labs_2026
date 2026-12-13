# dragon-rider-core/src/main/java/org/dragonrider/audit

**Purpose:** Provides Audit and monitoring related to feature toggle

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.audit`

## Key Java files

- `Event.java` - class implements `Serializable`, `Comparable` - Audit information relevant to features.
- `EventBuilder.java` - class - Event builder (no javadoc; purpose inferred from name).
- `EventConstants.java` - class - Constant for Events.
- `EventPublisher.java` - class - Default implementation of repository.
- `EventQueryDefinition.java` - class implements `Serializable` - Sample Query into Event Repository.
- `EventRejectedExecutionHandler.java` - class implements `RejectedExecutionHandler` - Handle Rejects when publishing event.
- `EventSeries.java` - class extends `TreeSet` - Proposal of data structure to store a set of events.
- `EventWorker.java` - class implements `Callable` - Worker to save Event into EventRepository asynchronously.
- `MutableHitCount.java` - class - Utility class to perform some computation.
- `PublisherThreadFactory.java` - class implements `ThreadFactory` - Proposition of creation of new theards to enforce thread names.*

## Subfolders

- [`chart/`](chart/agents.md) - Provides a set of beans to display feature toggle metrics graphically (bar, pie, serie...)
- [`proxy/`](proxy/agents.md) - Provides Proxies class for stores, they update audit on each operation.
- [`repository/`](repository/agents.md) - Provides repositories (inmemory, jdbc) to store audit metrics and events.
