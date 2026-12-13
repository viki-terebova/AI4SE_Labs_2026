# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/store

**Purpose:** Package `org.dragonrider.dragonhoard.store`: 3 Java types (EventStoreDragonHoard, PropertyStoreDragonHoard, RelicVaultDragonHoard).

Module: `dragon-rider-store-dragon-hoard` | Source set: `main` | Java package: `org.dragonrider.dragonhoard.store`

## Key Java files

- `EventStoreDragonHoard.java` - class extends `AbstractEventRepository` - Implementation of DragonHoardEventView for Mongo.
- `PropertyStoreDragonHoard.java` - class extends `AbstractPropertyStore` - Implementation of the store with REST.
- `RelicVaultDragonHoard.java` - class extends `AbstractRelicVault` - Implementation of store using DragonHoardConnection connection.

Tests for this package: `../../../../../../test/java/org/dragonrider/dragonhoard/store`.
