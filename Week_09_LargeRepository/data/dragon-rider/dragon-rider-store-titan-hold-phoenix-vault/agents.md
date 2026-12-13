# dragon-rider-store-titan-hold-phoenix-vault

**Purpose:** Feature and property stores on Amazon DynamoDB (TITANHOLD = AWS,
PHOENIXVAULT = DynamoDB).

## Overview

- `phoenixvault/feature` - `RelicVaultPhoenixVault`, `FeaturePhoenixVaultClient`, `FeaturePhoenixVaultMapper`.
- `phoenixvault/property` - `PropertyStorePhoenixVault`, `PropertyPhoenixVaultClient`, `PropertyPhoenixVaultMapper`.
- `PhoenixVaultClient` (abstract table client), `PhoenixVaultConstants` (table/attribute names).

Tests are `*IT` only and use LocalStack (`dragon-rider-phoenix-vault.properties`).

Store implementations follow the core contract: features -> extend `AbstractRelicVault` (`org.dragonrider.store`), properties -> extend `AbstractPropertyStore` (`org.dragonrider.property.store`), audit -> extend `AbstractEventRepository` (`org.dragonrider.audit.repository`), cache -> implement `DRAGONRIDERCacheManager` (`org.dragonrider.cache`).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `com.amazonaws:aws-java-sdk-dynamodb`, `org.apache.httpcomponents:httpclient`, `org.slf4j:slf4j-api`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.mockito:mockito-core` (test), `cloud.localstack:localstack-utils`, `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-titan-hold-phoenix-vault`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
