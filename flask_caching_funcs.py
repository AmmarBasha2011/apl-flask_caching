"""مولّد تلقائياً — مكتبة flask_caching لـ APL.

مكتبة flask_caching للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_caching، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_CACHING_FUNCS = {
    "فلاسك_كاتشينج_باكيندس_أساس_أساس_ذاكرة_مؤقتة": "flask_caching.backends.base.BaseCache",
    "فلاسك_كاتشينج_باكيندس_أساس_أساس_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.base.BaseCache.factory",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_ذاكرة_مؤقتة": "flask_caching.backends.rediscache.RedisCache",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.rediscache.RedisCache.factory",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_ذاكرة_مؤقتة_ونلينك": "flask_caching.backends.rediscache.RedisCache.unlink",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_سينتينيل_ذاكرة_مؤقتة": "flask_caching.backends.rediscache.RedisSentinelCache",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_سينتينيل_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.rediscache.RedisSentinelCache.factory",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_كلوستير_ذاكرة_مؤقتة": "flask_caching.backends.rediscache.RedisClusterCache",
    "فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_كلوستير_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.rediscache.RedisClusterCache.factory",
    "فلاسك_كاتشينج_باكيندس_سيمبليكاتش_سيمبل_ذاكرة_مؤقتة": "flask_caching.backends.simplecache.SimpleCache",
    "فلاسك_كاتشينج_باكيندس_سيمبليكاتش_سيمبل_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.simplecache.SimpleCache.factory",
    "فلاسك_كاتشينج_باكيندس_فيليسيستيمكاتش_ملف_سيستيم_ذاكرة_مؤقتة": "flask_caching.backends.filesystemcache.FileSystemCache",
    "فلاسك_كاتشينج_باكيندس_فيليسيستيمكاتش_ملف_سيستيم_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.filesystemcache.FileSystemCache.factory",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_SASL_ميمكاتشيد_ذاكرة_مؤقتة": "flask_caching.backends.memcache.SASLMemcachedCache",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_SASL_ميمكاتشيد_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.memcache.SASLMemcachedCache.factory",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة": "flask_caching.backends.memcache.SpreadSASLMemcachedCache",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_احذف": "flask_caching.backends.memcache.SpreadSASLMemcachedCache.delete",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_جلب": "flask_caching.backends.memcache.SpreadSASLMemcachedCache.get",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_ضبط": "flask_caching.backends.memcache.SpreadSASLMemcachedCache.set",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.memcache.SpreadSASLMemcachedCache.factory",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_ميمكاتشيد_ذاكرة_مؤقتة": "flask_caching.backends.memcache.MemcachedCache",
    "فلاسك_كاتشينج_باكيندس_ميمكاتش_ميمكاتشيد_ذاكرة_مؤقتة_فاكتوري": "flask_caching.backends.memcache.MemcachedCache.factory",
    "فلاسك_كاتشينج_باكيندس_نولكاتش_نول_ذاكرة_مؤقتة": "flask_caching.backends.nullcache.NullCache",
    "فلاسك_كاتشينج_باكيندس_نولكاتش_نول_ذاكرة_مؤقتة_يملك": "flask_caching.backends.nullcache.NullCache.has",
    "فلاسك_كاتشينج_جينجا_2_يكست_ذاكرة_مؤقتة_يكستينسيون": "flask_caching.jinja2ext.CacheExtension",
    "فلاسك_كاتشينج_جينجا_2_يكست_ذاكرة_مؤقتة_يكستينسيون_بارس": "flask_caching.jinja2ext.CacheExtension.parse",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة": "flask_caching.Cache",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_أضف": "flask_caching.Cache.add",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف": "flask_caching.Cache.delete",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_كثير": "flask_caching.Cache.delete_many",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_مخزّن": "flask_caching.Cache.delete_cached",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_ميمويزيد": "flask_caching.Cache.delete_memoized",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_ميمويزيد_فيرهاش": "flask_caching.Cache.delete_memoized_verhash",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_امسح": "flask_caching.Cache.clear",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_جلب": "flask_caching.Cache.get",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_جلب_قاموس": "flask_caching.Cache.get_dict",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_جلب_كثير": "flask_caching.Cache.get_many",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_ضبط": "flask_caching.Cache.set",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_ضبط_كثير": "flask_caching.Cache.set_many",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_مخزّن": "flask_caching.Cache.cached",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_ميمويز": "flask_caching.Cache.memoize",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_ونلينك": "flask_caching.Cache.unlink",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_يملك": "flask_caching.Cache.has",
    "فلاسك_كاتشينج_ذاكرة_مؤقتة_ينيت_اب": "flask_caching.Cache.init_app",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_أضف": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.add",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.delete",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف_كثير": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.delete_many",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_امسح": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.clear",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_جلب": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.get",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_ضبط": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.set",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_فاكتوري": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.factory",
    "فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_يملك": "flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.has",
    "فلاسك_كاتشينج_كونتريب_وسجيكاتش_UWSGI_ذاكرة_مؤقتة": "flask_caching.contrib.uwsgicache.UWSGICache",
    "فلاسك_كاتشينج_كونتريب_وسجيكاتش_UWSGI_ذاكرة_مؤقتة_فاكتوري": "flask_caching.contrib.uwsgicache.UWSGICache.factory",
    "فلاسك_كاتشينج_مخزّن_ريسبونس": "flask_caching.CachedResponse",
    "فلاسك_كاتشينج_وتيلس_اربط_جينيراتور": "flask_caching.utils.join_generator",
    "فلاسك_كاتشينج_وتيلس_جلب_ارج_افتراضي": "flask_caching.utils.get_arg_default",
    "فلاسك_كاتشينج_وتيلس_جلب_ارج_ناميس": "flask_caching.utils.get_arg_names",
    "فلاسك_كاتشينج_وتيلس_جلب_فونكتيون_باراميتيرس": "flask_caching.utils.get_function_parameters",
    "فلاسك_كاتشينج_وتيلس_جلب_يد": "flask_caching.utils.get_id",
    "فلاسك_كاتشينج_وتيلس_فونكتيون_ناميسباك": "flask_caching.utils.function_namespace",
    "فلاسك_كاتشينج_وتيلس_كويري_ارجس_اس_أزواج": "flask_caching.utils.query_args_as_pairs",
    "فلاسك_كاتشينج_وتيلس_ماك_تيمبلات_فراجمينت_مفتاح": "flask_caching.utils.make_template_fragment_key",
    "فلاسك_كاتشينج_وتيلس_نورماليز_مهلة": "flask_caching.utils.normalize_timeout",
    "فلاسك_كاتشينج_وتيلس_وانتس_ارجس": "flask_caching.utils.wants_args",
    "فلاسك_كاتشينج_وتيلس_وانتس_يكسترا_ارجس": "flask_caching.utils.wants_extra_args",
}

FLASK_CACHING_CONSTS = {
    "فلاسك_كاتشينج_جينجا_2_يكست_JINJA_CACHE_ATTR_NAME": "flask_caching.jinja2ext.JINJA_CACHE_ATTR_NAME",
    "فلاسك_كاتشينج_فيرسيون_مهلة": "flask_caching.VERSION_TIMEOUT",
    "فلاسك_كاتشينج_وتيلس_تيمبلات_فراجمينت_KEY_تيمبلات": "flask_caching.utils.TEMPLATE_FRAGMENT_KEY_TEMPLATE",
}

IMPORT_MODULES = ['flask_caching', 'flask_caching.backends.base', 'flask_caching.backends.filesystemcache', 'flask_caching.backends.memcache', 'flask_caching.backends.nullcache', 'flask_caching.backends.rediscache', 'flask_caching.backends.simplecache', 'flask_caching.contrib.googlecloudstoragecache', 'flask_caching.contrib.uwsgicache', 'flask_caching.jinja2ext', 'flask_caching.utils']
IMPORT_CHECK = r"(?<![\w.])(?:flask_caching)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_CACHING_HELP = [
    "# flask_caching - مكتبة flask_caching للغة APL",
]

_FLASK_CACHING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_caching_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_CACHING_CONSTS:
        return FLASK_CACHING_CONSTS[word]
    if word in FLASK_CACHING_FUNCS:
        return FLASK_CACHING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_CACHING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_CACHING_TOKEN.sub(_flask_caching_replace, text)
