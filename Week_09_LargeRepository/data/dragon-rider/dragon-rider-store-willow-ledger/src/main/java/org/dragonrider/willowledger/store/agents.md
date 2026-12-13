# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store

**Purpose:** Implementation of RelicVault to persist data into RDBMS through JDBC

Module: `dragon-rider-store-willow-ledger` | Source set: `main` | Java package: `org.dragonrider.willowledger.store`

## Key Java files

- `AuditLedger.java` - class extends `AbstractEventRepository` - Implementation of EventRepository to leverage on Spring Security.
- `CustodyLedger.java` - class extends `AbstractPropertyStore` - Implementation of PropertyStore with WillowLedger. [annotated @Repository]
- `TreasuryLedger.java` - class extends `AbstractRelicVault` - Implementation of RelicVault to work with RDBMS through JDBC. [annotated @Repository]

## Subfolders

- [`dto/`](dto/agents.md) - Package `org.dragonrider.willowledger.store.dto`: 1 Java type (HitCountDto).
- [`rowmapper/`](rowmapper/agents.md) - Spring rowmappers which marshall ResultSet into POJO
