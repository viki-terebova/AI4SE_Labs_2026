# dragon-rider-core/src/test/java/org/dragonrider/test/audit

**Purpose:** Package `org.dragonrider.test.audit`: 9 test classes (AbstractEventRepositoryTest, AuditBeanTest, EventWorkerTest, InMemoryEventRepositoryTest, ...).

Module: `dragon-rider-core` | Source set: `test` | Java package: `org.dragonrider.test.audit`

## Key Java files

- `AbstractEventRepositoryTest.java` - abstract class - Superclass to test EventRepository. [16 @Test]
- `AuditBeanTest.java` - class - Use bean Accessors to raise test coverage. [9 @Test]
- `EventWorkerTest.java` - class - Tests for event worker. [4 @Test]
- `InMemoryEventRepositoryTest.java` - class extends `AbstractEventRepositoryTest` - Test for publisher and InMemory Event repository.
- `PropertyStoreAuditProxyTest.java` - class extends `AbstractPropertyStoreJunitTest` - Tests for property store audit proxy. [1 @Test]
- `RelicVaultAuditProxyTest.java` - class extends `CoreRelicVaultTestSupport` - Tests for relic vault audit proxy. [2 @Test]
- `SettlementLedgerSchemaTest.java` - class - Check DB and create Schema. [1 @Test]
- `SettlementLedgerTest.java` - class extends `AbstractEventRepositoryTest` - Unit testing of JDBC implementation of EventRepository.
- `SettlementLedgerWithSchema.java` - class - Tests for settlement ledger with schema. [1 @Test]
