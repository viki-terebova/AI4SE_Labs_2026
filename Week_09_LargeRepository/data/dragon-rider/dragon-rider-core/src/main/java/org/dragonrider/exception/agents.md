# dragon-rider-core/src/main/java/org/dragonrider/exception

**Purpose:** Provides custom unchecked (Runtime) exceptions raised by the framework (e.g FeatureNotFoundException).

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.exception`

## Key Java files

- `AuditAccessException.java` - class extends `RuntimeException` - Error when accessing AUDIT Tables.
- `FeatureAccessException.java` - class extends `RuntimeException` - Store could be parameterized to through exception when Feature not found.
- `FeatureAlreadyExistException.java` - class extends `RuntimeException` - Store could be parameterized to through exception when Feature not found.
- `FeatureNotFoundException.java` - class extends `RuntimeException` - Store could be parameterized to through exception when Feature not found.
- `GroupNotFoundException.java` - class extends `RuntimeException` - Group operations are available only if group exist, toherwise this exception is raised.
- `InvalidPropertyTypeException.java` - class extends `RuntimeException` - Invalid property type exception (no javadoc; purpose inferred from name).
- `PropertyAccessException.java` - class extends `RuntimeException` - Store could be parameterized to through exception when Feature not found.
- `PropertyAlreadyExistException.java` - class extends `RuntimeException` - Store could be parameterized to through exception when Feature not found.
- `PropertyNotFoundException.java` - class extends `RuntimeException` - Store could be parameterized to through exception when Property not found.
