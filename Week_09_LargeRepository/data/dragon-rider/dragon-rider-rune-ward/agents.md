# dragon-rider-rune-ward

**Purpose:** Spring Framework integration (AOP + IoC). Lets applications toggle implementations
declaratively and configure DragonRider from Spring XML.

## Overview

- `org.dragonrider.runeward` - `@Flip` annotation (put on interface methods, names a feature and an alternative bean), `FeatureAdvisor` (AOP `MethodInterceptor` that evaluates the feature and redirects the call), `FeatureAutoProxy` (auto-proxy creator scanning for `@Flip`), `ContextLocation`.
- `org.dragonrider.spring.autowire` - `@DRAGONRIDERFeature` / `@DRAGONRIDERProperty` field annotations and `AutowiredDRAGONRIDERBeanPostProcessor` that injects features/properties.
- `org.dragonrider.spring.namespace` - Spring XML namespace handler (`DragonRiderNameSpaceHandler`, bean definition parsers); schema `src/main/resources/springns-tags-1.4.xsd`, registered through `META-INF/spring.handlers` and `META-INF/spring.schemas`.
- `org.dragonrider.spring.placeholder` - `DragonRiderPropertiesPlaceHolderConfigurer` resolving `${...}` placeholders from a `PropertyStore`.

Tests: ~48 classes using Spring `applicationContext-*.xml` and `springctx-dragonridertags-*.xml` fixtures.
Used by `dragon-rider-herald-hall`. Run: `mvn -pl dragon-rider-rune-ward -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.slf4j:slf4j-api`, `org.springframework:spring-context`, `org.springframework:spring-test` (test), `org.springframework:spring-aspects` (test)

Used by: [`dragon-rider-herald-hall`](../dragon-rider-herald-hall/agents.md) (compile)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-rune-ward`.

## Other files

- `.gitignore` - Git ignore rules.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
