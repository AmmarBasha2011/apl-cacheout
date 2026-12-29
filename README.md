Last updated: 2026-12-04

# مكتبة cacheout للغة APL

مكتبة cacheout للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cacheout`.

## التثبيت

```
عمار مكتبة تحميل cacheout
```

أو من داخل مشروعك:

```apl
استورد cacheout
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cacheout`، فلازم تكون متسطبة:

```
pip install cacheout
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 69، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات` | `cacheout.stats.CacheStats` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_إلى_قاموس` | `cacheout.stats.CacheStats.to_dict` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_انسخ` | `cacheout.stats.CacheStats.copy` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير` | `cacheout.stats.CacheStatsTracker` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_باوس` | `cacheout.stats.CacheStatsTracker.pause` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ديسابل` | `cacheout.stats.CacheStatsTracker.disable` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ريسوم` | `cacheout.stats.CacheStatsTracker.resume` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ريسيت` | `cacheout.stats.CacheStatsTracker.reset` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_معلومات` | `cacheout.stats.CacheStatsTracker.info` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_هل_اكتيف` | `cacheout.stats.CacheStatsTracker.is_active` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_هل_باوسيد` | `cacheout.stats.CacheStatsTracker.is_paused` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_هل_ينابليد` | `cacheout.stats.CacheStatsTracker.is_enabled` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينابل` | `cacheout.stats.CacheStatsTracker.enable` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينك_ميس_عدد` | `cacheout.stats.CacheStatsTracker.inc_miss_count` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينك_هيت_عدد` | `cacheout.stats.CacheStatsTracker.inc_hit_count` | دالة |
| `كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينك_يفيكتيون_عدد` | `cacheout.stats.CacheStatsTracker.inc_eviction_count` | دالة |
| `كاتشياوت_الأحدث_MRU_ذاكرة_مؤقتة` | `cacheout.mru.MRUCache` | دالة |
| `كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة` | `cacheout.lfu.LFUCache` | دالة |
| `كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_أضف` | `cacheout.lfu.LFUCache.add` | دالة |
| `كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_جلب` | `cacheout.lfu.LFUCache.get` | دالة |
| `كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_سيتوب` | `cacheout.lfu.LFUCache.setup` | دالة |
| `كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_ضبط` | `cacheout.lfu.LFUCache.set` | دالة |
| `كاتشياوت_الأقل_حديثاً_LRU_ذاكرة_مؤقتة` | `cacheout.lru.LRUCache` | دالة |
| `كاتشياوت_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_جلب` | `cacheout.lru.LRUCache.get` | دالة |
| `كاتشياوت_الأول_دخولاً_FIFO_ذاكرة_مؤقتة` | `cacheout.fifo.FIFOCache` | دالة |
| `كاتشياوت_دوري_RR_ذاكرة_مؤقتة` | `cacheout.rr.RRCache` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `cacheout.cache.Cache` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف` | `cacheout.cache.Cache.add` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف_كثير` | `cacheout.cache.Cache.add_many` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف` | `cacheout.cache.Cache.delete` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف_كثير` | `cacheout.cache.Cache.delete_many` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف_منتهي` | `cacheout.cache.Cache.delete_expired` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_اسحب_عنصراً` | `cacheout.cache.Cache.popitem` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_امسح` | `cacheout.cache.Cache.clear` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_انتهاء_تيميس` | `cacheout.cache.Cache.expire_times` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_انسخ` | `cacheout.cache.Cache.copy` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب` | `cacheout.cache.Cache.get` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_كثير` | `cacheout.cache.Cache.get_many` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_مدة_حياة` | `cacheout.cache.Cache.get_ttl` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_حجم` | `cacheout.cache.Cache.size` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_سيتوب` | `cacheout.cache.Cache.setup` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط` | `cacheout.cache.Cache.set` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_كثير` | `cacheout.cache.Cache.set_many` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_عناصر` | `cacheout.cache.Cache.items` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_فول` | `cacheout.cache.Cache.full` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_قيم` | `cacheout.cache.Cache.values` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كونفيجور` | `cacheout.cache.Cache.configure` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفاتيح` | `cacheout.cache.Cache.keys` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_منتهي` | `cacheout.cache.Cache.expired` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ميمويز` | `cacheout.cache.Cache.memoize` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يفيكت` | `cacheout.cache.Cache.evict` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يملك` | `cacheout.cache.Cache.has` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ريموفال_كاوس` | `cacheout.cache.RemovalCause` | دالة |
| `كاتشياوت_ذاكرة_مؤقتة_ميمويزيد_فونكتيون` | `cacheout.cache.MemoizedFunction` | دالة |
| `كاتشياوت_ليفو_LIFO_ذاكرة_مؤقتة` | `cacheout.lifo.LIFOCache` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير` | `cacheout.manager.CacheManager` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_امسح_كل` | `cacheout.manager.CacheManager.clear_all` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_ذاكرة_مؤقتة_ناميس` | `cacheout.manager.CacheManager.cache_names` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_ريجيستير` | `cacheout.manager.CacheManager.register` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_سيتوب` | `cacheout.manager.CacheManager.setup` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_كاتشيس` | `cacheout.manager.CacheManager.caches` | دالة |
| `كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_كونفيجور` | `cacheout.manager.CacheManager.configure` | دالة |
| `كاتشياوت_ميمويزاتيون_الأحدث_ميمويز` | `cacheout.memoization.mru_memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_الأقل_استخداماً_ميمويز` | `cacheout.memoization.lfu_memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_الأقل_حديثاً_ميمويز` | `cacheout.memoization.lru_memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_الأول_دخولاً_ميمويز` | `cacheout.memoization.fifo_memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_دوري_ميمويز` | `cacheout.memoization.rr_memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_ليفو_ميمويز` | `cacheout.memoization.lifo_memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_ميمويز` | `cacheout.memoization.memoize` | دالة |
| `كاتشياوت_ميمويزاتيون_افتراضي_أقصى_حجم` | `cacheout.memoization.DEFAULT_MAXSIZE` | ثابت |
