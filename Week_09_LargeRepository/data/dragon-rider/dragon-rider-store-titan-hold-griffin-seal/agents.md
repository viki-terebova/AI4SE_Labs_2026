# dragon-rider-store-titan-hold-griffin-seal

**Purpose:** `PropertyStore` backed by AWS SSM Parameter Store (TITANHOLD = AWS,
GRIFFINSEAL = SSM). Properties only - no feature store.

## Overview

- `org.dragonrider.awsssm.store.PropertyStoreTitanHoldGRIFFINSEAL` - the store (uses `aws-java-sdk-ssm`).

Tests: a Mockito-based unit test and `PropertyStoreTitanHoldGRIFFINSEALIT` (needs AWS credentials).

Tests subclass the shared suites from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and load the common dataset from `src/test/resources/dragon-rider.xml`. Classes ending in `IT` are skipped by the default `test` phase (root pom surefire excludes `**/*IT.java`) and need a live backend.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `org.apache.httpcomponents:httpclient`, `com.amazonaws:aws-java-sdk-ssm`, `junit:junit` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test), `org.mockito:mockito-core` (test), `org.springframework:spring-test` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-store-titan-hold-griffin-seal`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
