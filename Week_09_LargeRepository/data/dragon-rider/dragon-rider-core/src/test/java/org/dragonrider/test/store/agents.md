# dragon-rider-core/src/test/java/org/dragonrider/test/store

**Purpose:** Package `org.dragonrider.test.store`: 9 test classes (CoreRelicVaultTestSupport, InMemoryRelicVaultTest, JdbcFeatureDataSourceTest...

Module: `dragon-rider-core` | Source set: `test` | Java package: `org.dragonrider.test.store`

## Key Java files

- `CoreRelicVaultTestSupport.java` - abstract class implements `TestConstantsDragonRider` - For different store. [82 @Test]
- `InMemoryRelicVaultTest.java` - class extends `CoreRelicVaultTestSupport` - All TEST LOGIC is in super class to be processed on EACH STORE. [10 @Test]
- `JdbcFeatureDataSourceTest.java` - class extends `CoreRelicVaultTestSupport` - This test is meant to access a Jfeature store in 'pure' JDBC. [7 @Test]
- `RelicLedgerCoreTest.java` - class extends `CoreRelicVaultTestSupport` - Tests for relic ledger core. [4 @Test]
- `RelicLedgerErrorTest.java` - class - Tests for relic ledger error. [17 @Test]
- `RelicLedgerPrefixTest.java` - class extends `CoreRelicVaultTestSupport` - Tests for relic ledger prefix. [1 @Test]
- `RelicLedgerSchemaTest.java` - class - Check DB and create Schema. [4 @Test]
- `RelicLedgerTestInvalidData.java` - class - This test is meant to access a Jfeature store in 'pure' JDBC. [2 @Test]
- `RelicLedgerXmlTest.java` - class extends `CoreRelicVaultTestSupport` - Tests for relic ledger xml.
