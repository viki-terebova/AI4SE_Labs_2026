# dragon-rider-core/src/main/java/org/dragonrider/store

**Purpose:** Provides default stores to persist features (InMemory and JDBC).

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.store`

## Key Java files

- `AbstractRelicVault.java` - abstract class implements `RelicVault` - SuperClass for stores.
- `InMemoryRelicVault.java` - class extends `AbstractRelicVault` - Storing states of feature inmemory with initial values.
- `JdbcEventMapper.java` - class - Map resultset into Event
- `JdbcFeatureMapper.java` - class - Map resultset into Feature
- `JdbcQueryBuilder.java` - class - Create JDBC queries for DRAGONRIDER with capabilities to
- `JdbcStoreConstants.java` - class - Specialization of a Feature store to add sql query.
- `RelicLedger.java` - class extends `AbstractRelicVault` - Implementation of RelicVault to work with RDBMS through JDBC.

## Subfolders

- [`kv/`](kv/agents.md) - Package `org.dragonrider.store.kv`: 4 Java types (KeyValueDriver, KeyValueEventRepository, KeyValuePropertyStore, KeyValueRelicVault).
