# dragon-rider-citadel-watch/src/main/java/org/dragonrider/citadelwatch

**Purpose:** Provide MBean to work on features through CITADELWATCH.

Module: `dragon-rider-citadel-watch` | Source set: `main` | Java package: `org.dragonrider.citadelwatch`

## Key Java files

- `DRAGONRIDERMBean.java` - class - Publication of DragonRider class through CITADELWATCH. [annotated @Component, @ManagedResource]
- `RelicVaultMBean.java` - class - Relic vault m bean (no javadoc; purpose inferred from name).
- `RelicVaultMBeanSpring.java` - class implements `RelicVault` - Allow to process features logic through CITADELWATCH. [annotated @Component, @ManagedResource]

Tests for this package: `../../../../../test/java/org/dragonrider/citadelwatch`.

## Subfolders

- [`client/`](client/agents.md) - Declare your stores to remote CITADELWATCH application.
