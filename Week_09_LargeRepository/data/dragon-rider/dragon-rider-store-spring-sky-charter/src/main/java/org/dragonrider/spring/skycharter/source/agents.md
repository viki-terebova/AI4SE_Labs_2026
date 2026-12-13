# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/source

**Purpose:** Use DragonRider as data source for Spring Cloud Config

Module: `dragon-rider-store-spring-sky-charter` | Source set: `main` | Java package: `org.dragonrider.spring.skycharter.source`

## Key Java files

- `DragonRiderBootstrapConfiguration.java` - class - Custom bootstrap configuration to fetch properties from DRAGONRIDER as Well. [annotated @Configuration]
- `DragonRiderPropertySource.java` - class extends `EnumerablePropertySource` - Implementation of spring config PropertySource to inject properties from DragonRider (property Store).
- `DragonRiderPropertySourceLocator.java` - class implements `PropertySourceLocator` - Provide a bridge to load DRAGONRIDER properties as source for Spring Cloud Config.
