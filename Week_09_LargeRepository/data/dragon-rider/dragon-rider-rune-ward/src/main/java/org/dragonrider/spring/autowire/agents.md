# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/autowire

**Purpose:** Provide Injection of control and autowiring through dedicated annotation.

Module: `dragon-rider-rune-ward` | Source set: `main` | Java package: `org.dragonrider.spring.autowire`

## Key Java files

- `DRAGONRIDERFeature.java` - annotation - Dragonrider feature (no javadoc; purpose inferred from name). [annotated @Retention, @Target]
- `DRAGONRIDERProperty.java` - annotation - Dragonrider property (no javadoc; purpose inferred from name). [annotated @Retention, @Target]
- `AutowiredDRAGONRIDERBeanPostProcessor.java` - class implements `BeanPostProcessor` - When Proxified, analyze bean to eventually invoke ANOTHER implementation (flip up). [annotated @Component]
