# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard

**Purpose:** Package `org.dragonrider.dragonhoard`: 5 Java types (DragonHoardConnection, DragonHoardConstants, DragonHoardEventView, DragonHoardFeatureView, ...).

Module: `dragon-rider-store-dragon-hoard` | Source set: `main` | Java package: `org.dragonrider.dragonhoard`

## Key Java files

- `DragonHoardConnection.java` - class - Wrapper to handle connectivity to DragonHoard.
- `DragonHoardConstants.java` - class - Default settings to connect to dragonhoard.
- `DragonHoardEventView.java` - class extends `DragonHoardRepositorySupport` - Dragon hoard event view (no javadoc; purpose inferred from name).
- `DragonHoardFeatureView.java` - class extends `DragonHoardRepositorySupport` - Dragon hoard feature view (no javadoc; purpose inferred from name).
- `DragonHoardPropertyView.java` - class extends `DragonHoardRepositorySupport` - Dragon hoard property view (no javadoc; purpose inferred from name).

Tests for this package: `../../../../../test/java/org/dragonrider/dragonhoard`.

## Subfolders

- [`document/`](document/agents.md) - Package `org.dragonrider.dragonhoard.document`: 3 Java types (DragonHoardEvent, DragonHoardFeature, DragonHoardProperty).
- [`store/`](store/agents.md) - Package `org.dragonrider.dragonhoard.store`: 3 Java types (EventStoreDragonHoard, PropertyStoreDragonHoard, RelicVaultDragonHoard).
