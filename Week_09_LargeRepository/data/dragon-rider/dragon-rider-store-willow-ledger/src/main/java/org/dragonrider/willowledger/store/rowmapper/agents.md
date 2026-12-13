# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/rowmapper

**Purpose:** Spring rowmappers which marshall ResultSet into POJO

Module: `dragon-rider-store-willow-ledger` | Source set: `main` | Java package: `org.dragonrider.willowledger.store.rowmapper`

## Key Java files

- `CustomPropertyRowMapper.java` - class extends `JdbcPropertyMapper`; implements `RowMapper` - Convert resultset into EstateScroll.
- `EventRowMapper.java` - class extends `JdbcEventMapper`; implements `RowMapper` - Mapper to unmarshell an Event from result.
- `FeatureRowMapper.java` - class implements `RowMapper` - Mapper to convert result into
- `HitCountRowMapper.java` - class implements `RowMapper` - Technical Row Mapper.
- `RoleRowMapper.java` - class implements `RowMapper` - Implementation of JDBC store using Spring JDBC.
