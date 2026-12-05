# مكتبة httpr للغة APL

مكتبة httpr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `httpr`.

## التثبيت

```
عمار مكتبة تحميل httpr
```

أو من داخل مشروعك:

```apl
استورد httpr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `httpr`، فلازم تكون متسطبة:

```
pip install httpr
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 78، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتبر_HTTP_خطأ` | `httpr.HTTPError` | دالة |
| `هتبر_HTTP_ستاتوس_خطأ` | `httpr.HTTPStatusError` | دالة |
| `هتبر_أغلق_خطأ` | `httpr.CloseError` | دالة |
| `هتبر_احذف` | `httpr.delete` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس` | `httpr.AsyncStreamingResponse` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_أغلق` | `httpr.AsyncStreamingResponse.close` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_اريد` | `httpr.AsyncStreamingResponse.aread` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_اقرأ` | `httpr.AsyncStreamingResponse.read` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_اكلوس` | `httpr.AsyncStreamingResponse.aclose` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_تكرار_أسطر` | `httpr.AsyncStreamingResponse.iter_lines` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_تكرار_بايتات` | `httpr.AsyncStreamingResponse.iter_bytes` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_تكرار_نص` | `httpr.AsyncStreamingResponse.iter_text` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_ريس_فور_ستاتوس` | `httpr.AsyncStreamingResponse.raise_for_status` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_يتير_أسطر` | `httpr.AsyncStreamingResponse.aiter_lines` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_يتير_بايتات` | `httpr.AsyncStreamingResponse.aiter_bytes` | دالة |
| `هتبر_اسينك_ستريمينج_ريسبونس_يتير_نص` | `httpr.AsyncStreamingResponse.aiter_text` | دالة |
| `هتبر_اسينك_كلينت` | `httpr.AsyncClient` | دالة |
| `هتبر_اسينك_كلينت_أغلق` | `httpr.AsyncClient.close` | دالة |
| `هتبر_اسينك_كلينت_احذف` | `httpr.AsyncClient.delete` | دالة |
| `هتبر_اسينك_كلينت_اكلوس` | `httpr.AsyncClient.aclose` | دالة |
| `هتبر_اسينك_كلينت_باتش` | `httpr.AsyncClient.patch` | دالة |
| `هتبر_اسينك_كلينت_بوت` | `httpr.AsyncClient.put` | دالة |
| `هتبر_اسينك_كلينت_بوست` | `httpr.AsyncClient.post` | دالة |
| `هتبر_اسينك_كلينت_تدفق` | `httpr.AsyncClient.stream` | دالة |
| `هتبر_اسينك_كلينت_جلب` | `httpr.AsyncClient.get` | دالة |
| `هتبر_اسينك_كلينت_خيارات` | `httpr.AsyncClient.options` | دالة |
| `هتبر_اسينك_كلينت_رأس` | `httpr.AsyncClient.head` | دالة |
| `هتبر_اسينك_كلينت_ريكويست` | `httpr.AsyncClient.request` | دالة |
| `هتبر_اقرأ_خطأ` | `httpr.ReadError` | دالة |
| `هتبر_اقرأ_مهلة` | `httpr.ReadTimeout` | دالة |
| `هتبر_اكتب_خطأ` | `httpr.WriteError` | دالة |
| `هتبر_اكتب_مهلة` | `httpr.WriteTimeout` | دالة |
| `هتبر_باتش` | `httpr.patch` | دالة |
| `هتبر_بروتوكول_خطأ` | `httpr.ProtocolError` | دالة |
| `هتبر_بروكسي_خطأ` | `httpr.ProxyError` | دالة |
| `هتبر_بوت` | `httpr.put` | دالة |
| `هتبر_بوست` | `httpr.post` | دالة |
| `هتبر_بول_مهلة` | `httpr.PoolTimeout` | دالة |
| `هتبر_تدفق_خطأ` | `httpr.StreamError` | دالة |
| `هتبر_تدفق_كلوسيد` | `httpr.StreamClosed` | دالة |
| `هتبر_تدفق_كونسوميد` | `httpr.StreamConsumed` | دالة |
| `هتبر_ترانسبورت_خطأ` | `httpr.TransportError` | دالة |
| `هتبر_تو_كثير_ريديريكتس` | `httpr.TooManyRedirects` | دالة |
| `هتبر_جلب` | `httpr.get` | دالة |
| `هتبر_خيارات` | `httpr.options` | دالة |
| `هتبر_ديكودينج_خطأ` | `httpr.DecodingError` | دالة |
| `هتبر_رأس` | `httpr.head` | دالة |
| `هتبر_ريسبونس_نوت_اقرأ` | `httpr.ResponseNotRead` | دالة |
| `هتبر_ريكويست` | `httpr.request` | دالة |
| `هتبر_ريكويست_خطأ` | `httpr.RequestError` | دالة |
| `هتبر_ريكويست_نوت_اقرأ` | `httpr.RequestNotRead` | دالة |
| `هتبر_ريموت_بروتوكول_خطأ` | `httpr.RemoteProtocolError` | دالة |
| `هتبر_كاس_ينسينسيتيف_قاموس` | `httpr.CaseInsensitiveDict` | دالة |
| `هتبر_كاس_ينسينسيتيف_قاموس_اسحب` | `httpr.CaseInsensitiveDict.pop` | دالة |
| `هتبر_كاس_ينسينسيتيف_قاموس_جلب` | `httpr.CaseInsensitiveDict.get` | دالة |
| `هتبر_كاس_ينسينسيتيف_قاموس_حدّث` | `httpr.CaseInsensitiveDict.update` | دالة |
| `هتبر_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي` | `httpr.CaseInsensitiveDict.setdefault` | دالة |
| `هتبر_كلينت` | `httpr.Client` | دالة |
| `هتبر_كلينت_أغلق` | `httpr.Client.close` | دالة |
| `هتبر_كلينت_احذف` | `httpr.Client.delete` | دالة |
| `هتبر_كلينت_باتش` | `httpr.Client.patch` | دالة |
| `هتبر_كلينت_بوت` | `httpr.Client.put` | دالة |
| `هتبر_كلينت_بوست` | `httpr.Client.post` | دالة |
| `هتبر_كلينت_تدفق` | `httpr.Client.stream` | دالة |
| `هتبر_كلينت_جلب` | `httpr.Client.get` | دالة |
| `هتبر_كلينت_خيارات` | `httpr.Client.options` | دالة |
| `هتبر_كلينت_رأس` | `httpr.Client.head` | دالة |
| `هتبر_كلينت_ريكويست` | `httpr.Client.request` | دالة |
| `هتبر_كلينت_ريوبينيد_وارنينج` | `httpr.ClientReopenedWarning` | دالة |
| `هتبر_كلينت_كلوسيد` | `httpr.ClientClosed` | دالة |
| `هتبر_كوكي_كونفليكت` | `httpr.CookieConflict` | دالة |
| `هتبر_كونيكت_خطأ` | `httpr.ConnectError` | دالة |
| `هتبر_كونيكت_مهلة` | `httpr.ConnectTimeout` | دالة |
| `هتبر_لوكال_بروتوكول_خطأ` | `httpr.LocalProtocolError` | دالة |
| `هتبر_مهلة_استثناء` | `httpr.TimeoutException` | دالة |
| `هتبر_نيتورك_خطأ` | `httpr.NetworkError` | دالة |
| `هتبر_ونسوبورتيد_بروتوكول` | `httpr.UnsupportedProtocol` | دالة |
| `هتبر_ينفاليد_URL` | `httpr.InvalidURL` | دالة |
| `هتبر_TYPE_تشيكينج` | `httpr.TYPE_CHECKING` | ثابت |
| `هتبر_افتراضي_MAX_كونكورينسي` | `httpr.DEFAULT_MAX_CONCURRENCY` | ثابت |
