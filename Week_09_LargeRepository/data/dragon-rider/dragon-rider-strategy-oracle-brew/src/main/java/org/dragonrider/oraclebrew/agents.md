# dragon-rider-strategy-oracle-brew/src/main/java/org/dragonrider/oraclebrew

**Purpose:** Proposition of ToggleDoctrine delegating the evaluation of feature toggling to JBoss OracleBrew..

Module: `dragon-rider-strategy-oracle-brew` | Source set: `main` | Java package: `org.dragonrider.oraclebrew`

## Key Java files

- `DragonRiderOracleBrewRequest.java` - class - Wrapper Bean for dragonrider context ToggleContext to be used as OracleBrew Fact.
- `DragonRiderOracleBrewService.java` - class implements `Serializable` - Singleton pattern to instanciate drool Session once and be reused for each feature.
- `DragonRiderOracleBrewToggleDoctrine.java` - class extends `RevolvingDoctrine` - Proposition of ToggleDoctrine delegating the evaluation of feature toggling to the JBoss OracleBrew Rule Engine.

Tests for this package: `../../../../../test/java/org/dragonrider/oraclebrew`.
