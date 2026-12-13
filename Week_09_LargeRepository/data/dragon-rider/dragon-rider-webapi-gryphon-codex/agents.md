# dragon-rider-webapi-gryphon-codex

**Purpose:** Jersey 2 (GRYPHONCODEX = Jersey) implementation of the REST API from
`dragon-rider-webapi`, with API-key/basic-auth filters, and HTTP client stores that let a remote
application use a DragonRider REST endpoint as its feature/property store.

## Overview

- `org.dragonrider.web.api.DragonRiderApiApplicationGryphonCodex` - abstract Jersey `ResourceConfig`; extend it and provide the `ApiConfig` to publish the API.
- `web/api/security` - `DragonRiderAuthenticationFilter`, `DragonRiderAuthorizationFilter`, `DRAGONRIDERSecurityContextAuthenticationManager`.
- `web/api/filter` - `ApiKeyValidatorFilter`, Jersey application/request event listeners (logging).
- `org.dragonrider.web.jersey2.store` - `RelicVaultHttp` and `PropertyStoreHttp`: client stores calling the REST API; `web/api/utils/ClientHttpUtils` HTTP helpers.

Tests: ~28 classes run resources in the Jersey test framework (`spring-context.xml`, `test-WebApi-context.xml`, `dragon-rider.xml`); `RelicVaultHttpTest` reuses `RelicVaultTestSupport`.
Run: `mvn -pl dragon-rider-webapi-gryphon-codex -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-webapi`](../dragon-rider-webapi/agents.md) (compile)
- [`dragon-rider-utils-json`](../dragon-rider-utils-json/agents.md) (compile)
- [`dragon-rider-test`](../dragon-rider-test/agents.md) (test)

External libraries: `javax.ws.rs:javax.ws.rs-api`, `com.fasterxml.jackson.core:jackson-core`, `com.fasterxml.jackson.core:jackson-annotations`, `com.fasterxml.jackson.core:jackson-databind`, `com.fasterxml.jackson.dataformat:jackson-dataformat-xml`, `com.fasterxml.jackson.dataformat:jackson-dataformat-yaml`, `com.fasterxml.jackson.datatype:jackson-datatype-joda`, `com.fasterxml.jackson.jaxrs:jackson-jaxrs-base`, `com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider`, `javax.annotation:jsr250-api`, `org.glassfish.jersey.core:jersey-client`, `org.glassfish.jersey.core:jersey-common`, `org.glassfish.jersey.core:jersey-server`, `org.glassfish.jersey.media:jersey-media-json-jackson`, `org.glassfish.jersey.containers:jersey-container-servlet`, `org.glassfish.jersey.connectors:jersey-grizzly-connector`, `org.glassfish.jersey.test-framework:jersey-test-framework-core`, `org.glassfish.jersey.test-framework.providers:jersey-test-framework-provider-grizzly2`, `org.glassfish.grizzly:grizzly-http-servlet`, `javax.servlet:javax.servlet-api` (provided), `io.swagger:swagger-jersey2-jaxrs`, `org.springframework:spring-test` (test), `junit:junit` (test), `org.mockito:mockito-all` (test), `org.slf4j:jcl-over-slf4j` (test), `ch.qos.logback:logback-classic` (test)

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-webapi-gryphon-codex`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
