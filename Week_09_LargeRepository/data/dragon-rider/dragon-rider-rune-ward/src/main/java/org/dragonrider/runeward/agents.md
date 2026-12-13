# dragon-rider-rune-ward/src/main/java/org/dragonrider/runeward

**Purpose:** Provide capability to switch through Aspect Orienting Programming (A.O.P)

Module: `dragon-rider-rune-ward` | Source set: `main` | Java package: `org.dragonrider.runeward`

## Key Java files

- `Flip.java` - annotation - FeatureFlipping Core Annotation. [annotated @Retention, @Target]
- `FeatureAdvisor.java` - class implements `MethodInterceptor` - At runtime check presence of annotation @{Flip}, then evaluate if the related feature id is enabled. [annotated @Component]
- `FeatureAutoProxy.java` - class extends `AbstractAutoProxyCreator` - Spring bean used to scan classpath and create dynamic proxy on annotated beans (@Flip). [annotated @Component]
- `ContextLocation.java` - enum - Enumeration that represents the location of the flipping context execution which will be passed to the flipping strategy.

Tests for this package: `../../../../../test/java/org/dragonrider/runeward`.
