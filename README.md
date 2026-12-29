Last updated: 2026-12-04

# مكتبة flask_caching للغة APL

مكتبة flask_caching للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flask_caching`.

## التثبيت

```
عمار مكتبة تحميل flask_caching
```

أو من داخل مشروعك:

```apl
استورد flask_caching
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flask_caching`، فلازم تكون متسطبة:

```
pip install Flask-Caching
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 67، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاسك_كاتشينج_باكيندس_أساس_أساس_ذاكرة_مؤقتة` | `flask_caching.backends.base.BaseCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_أساس_أساس_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.base.BaseCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_ذاكرة_مؤقتة` | `flask_caching.backends.rediscache.RedisCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.rediscache.RedisCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_ذاكرة_مؤقتة_ونلينك` | `flask_caching.backends.rediscache.RedisCache.unlink` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_سينتينيل_ذاكرة_مؤقتة` | `flask_caching.backends.rediscache.RedisSentinelCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_سينتينيل_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.rediscache.RedisSentinelCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_كلوستير_ذاكرة_مؤقتة` | `flask_caching.backends.rediscache.RedisClusterCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_ريديسكاتش_ريديس_كلوستير_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.rediscache.RedisClusterCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_سيمبليكاتش_سيمبل_ذاكرة_مؤقتة` | `flask_caching.backends.simplecache.SimpleCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_سيمبليكاتش_سيمبل_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.simplecache.SimpleCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_فيليسيستيمكاتش_ملف_سيستيم_ذاكرة_مؤقتة` | `flask_caching.backends.filesystemcache.FileSystemCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_فيليسيستيمكاتش_ملف_سيستيم_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.filesystemcache.FileSystemCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_SASL_ميمكاتشيد_ذاكرة_مؤقتة` | `flask_caching.backends.memcache.SASLMemcachedCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_SASL_ميمكاتشيد_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.memcache.SASLMemcachedCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة` | `flask_caching.backends.memcache.SpreadSASLMemcachedCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_احذف` | `flask_caching.backends.memcache.SpreadSASLMemcachedCache.delete` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_جلب` | `flask_caching.backends.memcache.SpreadSASLMemcachedCache.get` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_ضبط` | `flask_caching.backends.memcache.SpreadSASLMemcachedCache.set` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.memcache.SpreadSASLMemcachedCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_ميمكاتشيد_ذاكرة_مؤقتة` | `flask_caching.backends.memcache.MemcachedCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_ميمكاتش_ميمكاتشيد_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.backends.memcache.MemcachedCache.factory` | دالة |
| `فلاسك_كاتشينج_باكيندس_نولكاتش_نول_ذاكرة_مؤقتة` | `flask_caching.backends.nullcache.NullCache` | دالة |
| `فلاسك_كاتشينج_باكيندس_نولكاتش_نول_ذاكرة_مؤقتة_يملك` | `flask_caching.backends.nullcache.NullCache.has` | دالة |
| `فلاسك_كاتشينج_جينجا_2_يكست_ذاكرة_مؤقتة_يكستينسيون` | `flask_caching.jinja2ext.CacheExtension` | دالة |
| `فلاسك_كاتشينج_جينجا_2_يكست_ذاكرة_مؤقتة_يكستينسيون_بارس` | `flask_caching.jinja2ext.CacheExtension.parse` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة` | `flask_caching.Cache` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_أضف` | `flask_caching.Cache.add` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف` | `flask_caching.Cache.delete` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_كثير` | `flask_caching.Cache.delete_many` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_مخزّن` | `flask_caching.Cache.delete_cached` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_ميمويزيد` | `flask_caching.Cache.delete_memoized` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_احذف_ميمويزيد_فيرهاش` | `flask_caching.Cache.delete_memoized_verhash` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_امسح` | `flask_caching.Cache.clear` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_جلب` | `flask_caching.Cache.get` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_جلب_قاموس` | `flask_caching.Cache.get_dict` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_جلب_كثير` | `flask_caching.Cache.get_many` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_ضبط` | `flask_caching.Cache.set` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_ضبط_كثير` | `flask_caching.Cache.set_many` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_مخزّن` | `flask_caching.Cache.cached` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_ميمويز` | `flask_caching.Cache.memoize` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_ونلينك` | `flask_caching.Cache.unlink` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_يملك` | `flask_caching.Cache.has` | دالة |
| `فلاسك_كاتشينج_ذاكرة_مؤقتة_ينيت_اب` | `flask_caching.Cache.init_app` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_أضف` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.add` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.delete` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف_كثير` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.delete_many` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_امسح` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.clear` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_جلب` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.get` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_ضبط` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.set` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.factory` | دالة |
| `فلاسك_كاتشينج_كونتريب_جوجليكلاودستوراجيكاتش_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_يملك` | `flask_caching.contrib.googlecloudstoragecache.GoogleCloudStorageCache.has` | دالة |
| `فلاسك_كاتشينج_كونتريب_وسجيكاتش_UWSGI_ذاكرة_مؤقتة` | `flask_caching.contrib.uwsgicache.UWSGICache` | دالة |
| `فلاسك_كاتشينج_كونتريب_وسجيكاتش_UWSGI_ذاكرة_مؤقتة_فاكتوري` | `flask_caching.contrib.uwsgicache.UWSGICache.factory` | دالة |
| `فلاسك_كاتشينج_مخزّن_ريسبونس` | `flask_caching.CachedResponse` | دالة |
| `فلاسك_كاتشينج_وتيلس_اربط_جينيراتور` | `flask_caching.utils.join_generator` | دالة |
| `فلاسك_كاتشينج_وتيلس_جلب_ارج_افتراضي` | `flask_caching.utils.get_arg_default` | دالة |
| `فلاسك_كاتشينج_وتيلس_جلب_ارج_ناميس` | `flask_caching.utils.get_arg_names` | دالة |
| `فلاسك_كاتشينج_وتيلس_جلب_فونكتيون_باراميتيرس` | `flask_caching.utils.get_function_parameters` | دالة |
| `فلاسك_كاتشينج_وتيلس_جلب_يد` | `flask_caching.utils.get_id` | دالة |
| `فلاسك_كاتشينج_وتيلس_فونكتيون_ناميسباك` | `flask_caching.utils.function_namespace` | دالة |
| `فلاسك_كاتشينج_وتيلس_كويري_ارجس_اس_أزواج` | `flask_caching.utils.query_args_as_pairs` | دالة |
| `فلاسك_كاتشينج_وتيلس_ماك_تيمبلات_فراجمينت_مفتاح` | `flask_caching.utils.make_template_fragment_key` | دالة |
| `فلاسك_كاتشينج_وتيلس_نورماليز_مهلة` | `flask_caching.utils.normalize_timeout` | دالة |
| `فلاسك_كاتشينج_وتيلس_وانتس_ارجس` | `flask_caching.utils.wants_args` | دالة |
| `فلاسك_كاتشينج_وتيلس_وانتس_يكسترا_ارجس` | `flask_caching.utils.wants_extra_args` | دالة |
| `فلاسك_كاتشينج_جينجا_2_يكست_JINJA_CACHE_ATTR_NAME` | `flask_caching.jinja2ext.JINJA_CACHE_ATTR_NAME` | ثابت |
| `فلاسك_كاتشينج_فيرسيون_مهلة` | `flask_caching.VERSION_TIMEOUT` | ثابت |
| `فلاسك_كاتشينج_وتيلس_تيمبلات_فراجمينت_KEY_تيمبلات` | `flask_caching.utils.TEMPLATE_FRAGMENT_KEY_TEMPLATE` | ثابت |
