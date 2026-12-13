# dragon-rider-store-willow-ledger/src/test/resources

**Purpose:** Test resources (fixtures, XML/SQL configs) for `dragon-rider-store-willow-ledger`.

Module: `dragon-rider-store-willow-ledger`

## Resources and config files

- `applicationContext-jdbc-test.xml` - Spring XML application context declaring `DataSourceTransactionManager`.
- `ddl-prefix-data.sql` - SQL script: 27 INSERT statements (seed data).
- `ddl-prefix-schema.sql` - SQL script: creates tables `T_DRAGONRIDER_FEATURES_01`, `T_DRAGONRIDER_ROLES_01`, `T_DRAGONRIDER_CUSTOM_PROPERTIES_01`, `T_DRAGONRIDER_PROPERTIES_01`, `T_DRAGONRIDER_AUDIT_01`.
- `ff-store.sql` - SQL script: 27 INSERT statements (seed data).
- `schemanamed-ff-store.sql` - SQL script: 27 INSERT statements (seed data).
