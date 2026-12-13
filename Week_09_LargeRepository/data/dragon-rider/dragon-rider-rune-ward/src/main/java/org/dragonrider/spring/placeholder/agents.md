# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/placeholder

**Purpose:** Substitutions in Spring XML Definition files with @dragonriderProperty

Module: `dragon-rider-rune-ward` | Source set: `main` | Java package: `org.dragonrider.spring.placeholder`

## Key Java files

- `DragonRiderPropertiesPlaceHolderConfigurer.java` - class implements `BeanFactoryPostProcessor`, `BeanFactoryAware`, `Ordered`, `BeanNameAware` - PostProcessorFactory used to perform replacement of @dragonriderProperty{""} in XML files by property value.
- `PropertiesPlaceHolderBeanDefinitionVisitor.java` - class extends `BeanDefinitionVisitor` - Pattern Bean Visitor.
