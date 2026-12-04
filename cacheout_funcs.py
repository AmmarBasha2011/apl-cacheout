"""مولّد تلقائياً — مكتبة cacheout لـ APL.

مكتبة cacheout للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cacheout، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CACHEOUT_FUNCS = {
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات": "cacheout.stats.CacheStats",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_إلى_قاموس": "cacheout.stats.CacheStats.to_dict",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_انسخ": "cacheout.stats.CacheStats.copy",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير": "cacheout.stats.CacheStatsTracker",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_باوس": "cacheout.stats.CacheStatsTracker.pause",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ديسابل": "cacheout.stats.CacheStatsTracker.disable",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ريسوم": "cacheout.stats.CacheStatsTracker.resume",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ريسيت": "cacheout.stats.CacheStatsTracker.reset",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_معلومات": "cacheout.stats.CacheStatsTracker.info",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_هل_اكتيف": "cacheout.stats.CacheStatsTracker.is_active",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_هل_باوسيد": "cacheout.stats.CacheStatsTracker.is_paused",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_هل_ينابليد": "cacheout.stats.CacheStatsTracker.is_enabled",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينابل": "cacheout.stats.CacheStatsTracker.enable",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينك_ميس_عدد": "cacheout.stats.CacheStatsTracker.inc_miss_count",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينك_هيت_عدد": "cacheout.stats.CacheStatsTracker.inc_hit_count",
    "كاتشياوت_إحصاءات_ذاكرة_مؤقتة_إحصاءات_تراكير_ينك_يفيكتيون_عدد": "cacheout.stats.CacheStatsTracker.inc_eviction_count",
    "كاتشياوت_الأحدث_MRU_ذاكرة_مؤقتة": "cacheout.mru.MRUCache",
    "كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة": "cacheout.lfu.LFUCache",
    "كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_أضف": "cacheout.lfu.LFUCache.add",
    "كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_جلب": "cacheout.lfu.LFUCache.get",
    "كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_سيتوب": "cacheout.lfu.LFUCache.setup",
    "كاتشياوت_الأقل_استخداماً_LFU_ذاكرة_مؤقتة_ضبط": "cacheout.lfu.LFUCache.set",
    "كاتشياوت_الأقل_حديثاً_LRU_ذاكرة_مؤقتة": "cacheout.lru.LRUCache",
    "كاتشياوت_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_جلب": "cacheout.lru.LRUCache.get",
    "كاتشياوت_الأول_دخولاً_FIFO_ذاكرة_مؤقتة": "cacheout.fifo.FIFOCache",
    "كاتشياوت_دوري_RR_ذاكرة_مؤقتة": "cacheout.rr.RRCache",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "cacheout.cache.Cache",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف": "cacheout.cache.Cache.add",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف_كثير": "cacheout.cache.Cache.add_many",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف": "cacheout.cache.Cache.delete",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف_كثير": "cacheout.cache.Cache.delete_many",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف_منتهي": "cacheout.cache.Cache.delete_expired",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_اسحب_عنصراً": "cacheout.cache.Cache.popitem",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_امسح": "cacheout.cache.Cache.clear",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_انتهاء_تيميس": "cacheout.cache.Cache.expire_times",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_انسخ": "cacheout.cache.Cache.copy",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب": "cacheout.cache.Cache.get",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_كثير": "cacheout.cache.Cache.get_many",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_مدة_حياة": "cacheout.cache.Cache.get_ttl",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_حجم": "cacheout.cache.Cache.size",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_سيتوب": "cacheout.cache.Cache.setup",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط": "cacheout.cache.Cache.set",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_كثير": "cacheout.cache.Cache.set_many",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_عناصر": "cacheout.cache.Cache.items",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_فول": "cacheout.cache.Cache.full",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_قيم": "cacheout.cache.Cache.values",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كونفيجور": "cacheout.cache.Cache.configure",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفاتيح": "cacheout.cache.Cache.keys",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_منتهي": "cacheout.cache.Cache.expired",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ميمويز": "cacheout.cache.Cache.memoize",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يفيكت": "cacheout.cache.Cache.evict",
    "كاتشياوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يملك": "cacheout.cache.Cache.has",
    "كاتشياوت_ذاكرة_مؤقتة_ريموفال_كاوس": "cacheout.cache.RemovalCause",
    "كاتشياوت_ذاكرة_مؤقتة_ميمويزيد_فونكتيون": "cacheout.cache.MemoizedFunction",
    "كاتشياوت_ليفو_LIFO_ذاكرة_مؤقتة": "cacheout.lifo.LIFOCache",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير": "cacheout.manager.CacheManager",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_امسح_كل": "cacheout.manager.CacheManager.clear_all",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_ذاكرة_مؤقتة_ناميس": "cacheout.manager.CacheManager.cache_names",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_ريجيستير": "cacheout.manager.CacheManager.register",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_سيتوب": "cacheout.manager.CacheManager.setup",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_كاتشيس": "cacheout.manager.CacheManager.caches",
    "كاتشياوت_ماناجير_ذاكرة_مؤقتة_ماناجير_كونفيجور": "cacheout.manager.CacheManager.configure",
    "كاتشياوت_ميمويزاتيون_الأحدث_ميمويز": "cacheout.memoization.mru_memoize",
    "كاتشياوت_ميمويزاتيون_الأقل_استخداماً_ميمويز": "cacheout.memoization.lfu_memoize",
    "كاتشياوت_ميمويزاتيون_الأقل_حديثاً_ميمويز": "cacheout.memoization.lru_memoize",
    "كاتشياوت_ميمويزاتيون_الأول_دخولاً_ميمويز": "cacheout.memoization.fifo_memoize",
    "كاتشياوت_ميمويزاتيون_دوري_ميمويز": "cacheout.memoization.rr_memoize",
    "كاتشياوت_ميمويزاتيون_ليفو_ميمويز": "cacheout.memoization.lifo_memoize",
    "كاتشياوت_ميمويزاتيون_ميمويز": "cacheout.memoization.memoize",
}

CACHEOUT_CONSTS = {
    "كاتشياوت_ميمويزاتيون_افتراضي_أقصى_حجم": "cacheout.memoization.DEFAULT_MAXSIZE",
}

IMPORT_MODULES = ['cacheout', 'cacheout.cache', 'cacheout.fifo', 'cacheout.lfu', 'cacheout.lifo', 'cacheout.lru', 'cacheout.manager', 'cacheout.memoization', 'cacheout.mru', 'cacheout.rr', 'cacheout.stats']
IMPORT_CHECK = r"(?<![\w.])(?:cacheout)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CACHEOUT_HELP = [
    "# cacheout - مكتبة cacheout للغة APL",
]

_CACHEOUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cacheout_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CACHEOUT_CONSTS:
        return CACHEOUT_CONSTS[word]
    if word in CACHEOUT_FUNCS:
        return CACHEOUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CACHEOUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CACHEOUT_TOKEN.sub(_cacheout_replace, text)
