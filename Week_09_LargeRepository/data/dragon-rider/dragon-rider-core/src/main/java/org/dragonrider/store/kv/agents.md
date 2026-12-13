# dragon-rider-core/src/main/java/org/dragonrider/store/kv

**Purpose:** Package `org.dragonrider.store.kv`: 4 Java types (KeyValueDriver, KeyValueEventRepository, KeyValuePropertyStore, KeyValueRelicVault).

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.store.kv`

## Key Java files

- `KeyValueDriver.java` - interface - Minimal implementation of key/Store.
- `KeyValueEventRepository.java` - class extends `AbstractEventRepository` - Common implementation of time-series and audit using J/V stores.
- `KeyValuePropertyStore.java` - class extends `AbstractPropertyStore` - Property store to work with key/value.
- `KeyValueRelicVault.java` - abstract class extends `AbstractRelicVault` - Superclass to work with Key/Value Stores.
