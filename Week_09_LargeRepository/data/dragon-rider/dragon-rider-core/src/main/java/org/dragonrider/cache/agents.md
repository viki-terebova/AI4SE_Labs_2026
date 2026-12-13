# dragon-rider-core/src/main/java/org/dragonrider/cache

**Purpose:** Provides a cache proxy in ordre to limit overhead when reading Feature or Pro^perties in external storages.

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.cache`

## Key Java files

- `DRAGONRIDERCacheManager.java` - interface - Cache Layer on top of RelicVault to enhance performances.
- `DragonRiderCacheProxy.java` - class implements `RelicVault`, `PropertyStore` - Access to RelicVault could generate some overhead and decrease performances.
- `InMemoryCacheEntry.java` - class implements `Serializable` - Cache entry with object and inserted Date.
- `InMemoryCacheManager.java` - class implements `DRAGONRIDERCacheManager` - Proposition of inmemory cache implementation.
- `Store2CachePollingScheduler.java` - class implements `Serializable` - Poll target stores on a fixed delay basis and fill cache to avoid reaching TTL of key.
- `Store2CachePollingWorker.java` - class implements `Runnable`, `Serializable` - Working thread to poll and fetch data from store and copy to local cache.
