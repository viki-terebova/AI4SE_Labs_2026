# dragon-rider-core/src/main/java/org/dragonrider/property/store

**Purpose:** Provides default stores to persist Properties (InMemory and JDBC).

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.property.store`

## Key Java files

- `PropertyStore.java` - interface - CRUD repository to perform operation on properties.
- `AbstractPropertyStore.java` - abstract class implements `PropertyStore` - Superclass for any property store.
- `EstateLedger.java` - class extends `AbstractPropertyStore` - Access information related to properties within database.
- `InMemoryPropertyStore.java` - class extends `AbstractPropertyStore` - Implementation of PropertyStore to keep properties in memory.
- `JdbcPropertyMapper.java` - class - Convert resultset into EstateScroll.
