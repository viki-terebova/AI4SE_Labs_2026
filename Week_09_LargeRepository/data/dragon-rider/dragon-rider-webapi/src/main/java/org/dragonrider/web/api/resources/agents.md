# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources

**Purpose:** REST Resources of the API

Module: `dragon-rider-webapi` | Source set: `main` | Java package: `org.dragonrider.web.api.resources`

## Key Java files

- `AbstractResource.java` - abstract class - SuperClass for common injections.
- `DragonRiderResource.java` - class extends `AbstractResource` - This is the parent class for DRAGONRIDER the REST API. [JAX-RS @Path("/dragonrider"); annotated @Api]
- `FeatureResource.java` - class extends `AbstractResource` - Represent a feature as WebResource. [JAX-RS @Path("/dragonrider/store/features/{uid}"); annotated @Api]
- `GroupResource.java` - class extends `AbstractResource` - WebResource representing a group of features. [JAX-RS @Path("/dragonrider/store/groups/{groupName}"); annotated @Api]
- `MonitoringResource.java` - class extends `AbstractResource` - Monitoring Resource. [JAX-RS @Path("/dragonrider/monitoring"); annotated @Api]
- `PropertyResource.java` - class extends `AbstractResource` - WebResource representing the store. [JAX-RS @Path("/dragonrider/propertyStore/properties/{name}"); annotated @Api]
- `PropertyStoreResource.java` - class extends `AbstractResource` - Property store resource (no javadoc; purpose inferred from name). [JAX-RS @Path("/dragonrider/propertyStore"); annotated @Api]
- `RelicVaultResource.java` - class extends `AbstractResource` - WebResource representing the store. [JAX-RS @Path("/dragonrider/store"); annotated @Api]
- `RuntimeExceptionMapper.java` - class implements `ExceptionMapper` - Encapsulation of exception during FeatureWebService accesses. [annotated @Provider]

## Subfolders

- [`domain/`](domain/agents.md) - POJO used in REST interfaces (ApiBeans)
