# dragon-rider-core/src/test/java/org/dragonrider/test

**Purpose:** Package `org.dragonrider.test`: 8 test classes (AbstractDragonRiderTest, AssertDragonRider, DefinedPermissionSecurityManager...

Module: `dragon-rider-core` | Source set: `test` | Java package: `org.dragonrider.test`

## Key Java files

- `TestConstantsDragonRider.java` - interface - For coherence, each store implementation will be tested with same dataset.
- `AbstractDragonRiderTest.java` - abstract class implements `TestConstantsDragonRider` - Abstract Internal Class to Test DRAGONRIDER. [1 @Test]
- `AssertDragonRider.java` - class - Give utilities method for tests.
- `DefinedPermissionSecurityManager.java` - class extends `AbstractAuthorizationManager` - Tests for defined permission security manager.
- `DragonRiderInitializationTest.java` - class - Test class for DragonRider initializations. [3 @Test]
- `DragonRiderTest.java` - class extends `AbstractDragonRiderTest` - Test operations over DragonRider [33 @Test]
- `DragonRider_autocreate_multithreaded_Test.java` - class extends `AbstractDragonRiderTest` - Test parallel operations with autocreate=true over DragonRider [3 @Test]
- `FeatureTest.java` - class - Testing Bean Feature initialization. [21 @Test]

## Subfolders

- [`audit/`](audit/agents.md) - Package `org.dragonrider.test.audit`: 9 test classes (AbstractEventRepositoryTest, AuditBeanTest, EventWorkerTest, InMemoryEventRepositoryTest, ...).
- [`cache/`](cache/agents.md) - Package `org.dragonrider.test.cache`: 3 test classes (CacheProxyTest, CacheProxyWithPollingTest, InMemoryCacheTest).
- [`parser/`](parser/agents.md) - Package `org.dragonrider.test.parser`: 3 test classes (FeatureXmlParserTest, ParameterUtilsTest, XmlParserTest).
- [`property/`](property/agents.md) - Package `org.dragonrider.test.property`: 10 test classes (AbstractPropertyStoreJunitTest, CardinalPoint, EstateLedgerErrorTest...
- [`security/`](security/agents.md) - Package `org.dragonrider.test.security`: 1 test class (AuthorizationManagementTest).
- [`store/`](store/agents.md) - Package `org.dragonrider.test.store`: 9 test classes (CoreRelicVaultTestSupport, InMemoryRelicVaultTest, JdbcFeatureDataSourceTest...
- [`strategy/`](strategy/agents.md) - Package `org.dragonrider.test.strategy`: 5 test classes (ClientFilterStrategyTest, OfficeHourStrategyTest, PonderationStrategyTest...
- [`utils/`](utils/agents.md) - Package `org.dragonrider.test.utils`: 8 test classes (ExceptionsTest, FeatureJsonMarshallTest, GenerationUtilTest, IOUtilsTest, ...).
- [`web/`](web/agents.md) - Package `org.dragonrider.test.web`: 1 test class (ApiConfigTest).
