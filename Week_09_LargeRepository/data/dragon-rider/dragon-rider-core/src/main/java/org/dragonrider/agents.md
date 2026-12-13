# dragon-rider-core/src/main/java/org/dragonrider

**Purpose:** Main classes to use and administrate Features and Properties.

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider`

## Key Java files

- `DragonRider.java` - class - Principal class stands as public api to work with DRAGONRIDER.

Tests for this package: `../../../../test/java/org/dragonrider`.

## Subfolders

- [`audit/`](audit/agents.md) - Provides Audit and monitoring related to feature toggle
- [`cache/`](cache/agents.md) - Provides a cache proxy in ordre to limit overhead when reading Feature or Pro^perties in external storages.
- [`conf/`](conf/agents.md) - Provides parsers to initialize the framework with xml definition files.
- [`core/`](core/agents.md) - Provides core classes and beans (as Feature, RelicVault) to implement feature toggle.
- [`exception/`](exception/agents.md) - Provides custom unchecked (Runtime) exceptions raised by the framework (e.g FeatureNotFoundException).
- [`mapper/`](mapper/agents.md) - Provides interfaces and abstraction to implement mapping from beans to storage technology.
- [`property/`](property/agents.md) - Provides beans to work with dragonrider types Property .
- [`security/`](security/agents.md) - Provides definitions for security (permissions) in Feature Toggle
- [`store/`](store/agents.md) - Provides default stores to persist features (InMemory and JDBC).
- [`strategy/`](strategy/agents.md) - Provides ad-hoc flipping strategies for business and infrastructure Toggles.
- [`utils/`](utils/agents.md) - Provides utilities static classes (File, IO, Time...)
- [`web/`](web/agents.md) - Provides bean definitions to work with web (API).
