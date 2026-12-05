"""مولّد تلقائياً — مكتبة httpr لـ APL.

مكتبة httpr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية httpr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTPR_FUNCS = {
    "هتبر_HTTP_خطأ": "httpr.HTTPError",
    "هتبر_HTTP_ستاتوس_خطأ": "httpr.HTTPStatusError",
    "هتبر_أغلق_خطأ": "httpr.CloseError",
    "هتبر_احذف": "httpr.delete",
    "هتبر_اسينك_ستريمينج_ريسبونس": "httpr.AsyncStreamingResponse",
    "هتبر_اسينك_ستريمينج_ريسبونس_أغلق": "httpr.AsyncStreamingResponse.close",
    "هتبر_اسينك_ستريمينج_ريسبونس_اريد": "httpr.AsyncStreamingResponse.aread",
    "هتبر_اسينك_ستريمينج_ريسبونس_اقرأ": "httpr.AsyncStreamingResponse.read",
    "هتبر_اسينك_ستريمينج_ريسبونس_اكلوس": "httpr.AsyncStreamingResponse.aclose",
    "هتبر_اسينك_ستريمينج_ريسبونس_تكرار_أسطر": "httpr.AsyncStreamingResponse.iter_lines",
    "هتبر_اسينك_ستريمينج_ريسبونس_تكرار_بايتات": "httpr.AsyncStreamingResponse.iter_bytes",
    "هتبر_اسينك_ستريمينج_ريسبونس_تكرار_نص": "httpr.AsyncStreamingResponse.iter_text",
    "هتبر_اسينك_ستريمينج_ريسبونس_ريس_فور_ستاتوس": "httpr.AsyncStreamingResponse.raise_for_status",
    "هتبر_اسينك_ستريمينج_ريسبونس_يتير_أسطر": "httpr.AsyncStreamingResponse.aiter_lines",
    "هتبر_اسينك_ستريمينج_ريسبونس_يتير_بايتات": "httpr.AsyncStreamingResponse.aiter_bytes",
    "هتبر_اسينك_ستريمينج_ريسبونس_يتير_نص": "httpr.AsyncStreamingResponse.aiter_text",
    "هتبر_اسينك_كلينت": "httpr.AsyncClient",
    "هتبر_اسينك_كلينت_أغلق": "httpr.AsyncClient.close",
    "هتبر_اسينك_كلينت_احذف": "httpr.AsyncClient.delete",
    "هتبر_اسينك_كلينت_اكلوس": "httpr.AsyncClient.aclose",
    "هتبر_اسينك_كلينت_باتش": "httpr.AsyncClient.patch",
    "هتبر_اسينك_كلينت_بوت": "httpr.AsyncClient.put",
    "هتبر_اسينك_كلينت_بوست": "httpr.AsyncClient.post",
    "هتبر_اسينك_كلينت_تدفق": "httpr.AsyncClient.stream",
    "هتبر_اسينك_كلينت_جلب": "httpr.AsyncClient.get",
    "هتبر_اسينك_كلينت_خيارات": "httpr.AsyncClient.options",
    "هتبر_اسينك_كلينت_رأس": "httpr.AsyncClient.head",
    "هتبر_اسينك_كلينت_ريكويست": "httpr.AsyncClient.request",
    "هتبر_اقرأ_خطأ": "httpr.ReadError",
    "هتبر_اقرأ_مهلة": "httpr.ReadTimeout",
    "هتبر_اكتب_خطأ": "httpr.WriteError",
    "هتبر_اكتب_مهلة": "httpr.WriteTimeout",
    "هتبر_باتش": "httpr.patch",
    "هتبر_بروتوكول_خطأ": "httpr.ProtocolError",
    "هتبر_بروكسي_خطأ": "httpr.ProxyError",
    "هتبر_بوت": "httpr.put",
    "هتبر_بوست": "httpr.post",
    "هتبر_بول_مهلة": "httpr.PoolTimeout",
    "هتبر_تدفق_خطأ": "httpr.StreamError",
    "هتبر_تدفق_كلوسيد": "httpr.StreamClosed",
    "هتبر_تدفق_كونسوميد": "httpr.StreamConsumed",
    "هتبر_ترانسبورت_خطأ": "httpr.TransportError",
    "هتبر_تو_كثير_ريديريكتس": "httpr.TooManyRedirects",
    "هتبر_جلب": "httpr.get",
    "هتبر_خيارات": "httpr.options",
    "هتبر_ديكودينج_خطأ": "httpr.DecodingError",
    "هتبر_رأس": "httpr.head",
    "هتبر_ريسبونس_نوت_اقرأ": "httpr.ResponseNotRead",
    "هتبر_ريكويست": "httpr.request",
    "هتبر_ريكويست_خطأ": "httpr.RequestError",
    "هتبر_ريكويست_نوت_اقرأ": "httpr.RequestNotRead",
    "هتبر_ريموت_بروتوكول_خطأ": "httpr.RemoteProtocolError",
    "هتبر_كاس_ينسينسيتيف_قاموس": "httpr.CaseInsensitiveDict",
    "هتبر_كاس_ينسينسيتيف_قاموس_اسحب": "httpr.CaseInsensitiveDict.pop",
    "هتبر_كاس_ينسينسيتيف_قاموس_جلب": "httpr.CaseInsensitiveDict.get",
    "هتبر_كاس_ينسينسيتيف_قاموس_حدّث": "httpr.CaseInsensitiveDict.update",
    "هتبر_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي": "httpr.CaseInsensitiveDict.setdefault",
    "هتبر_كلينت": "httpr.Client",
    "هتبر_كلينت_أغلق": "httpr.Client.close",
    "هتبر_كلينت_احذف": "httpr.Client.delete",
    "هتبر_كلينت_باتش": "httpr.Client.patch",
    "هتبر_كلينت_بوت": "httpr.Client.put",
    "هتبر_كلينت_بوست": "httpr.Client.post",
    "هتبر_كلينت_تدفق": "httpr.Client.stream",
    "هتبر_كلينت_جلب": "httpr.Client.get",
    "هتبر_كلينت_خيارات": "httpr.Client.options",
    "هتبر_كلينت_رأس": "httpr.Client.head",
    "هتبر_كلينت_ريكويست": "httpr.Client.request",
    "هتبر_كلينت_ريوبينيد_وارنينج": "httpr.ClientReopenedWarning",
    "هتبر_كلينت_كلوسيد": "httpr.ClientClosed",
    "هتبر_كوكي_كونفليكت": "httpr.CookieConflict",
    "هتبر_كونيكت_خطأ": "httpr.ConnectError",
    "هتبر_كونيكت_مهلة": "httpr.ConnectTimeout",
    "هتبر_لوكال_بروتوكول_خطأ": "httpr.LocalProtocolError",
    "هتبر_مهلة_استثناء": "httpr.TimeoutException",
    "هتبر_نيتورك_خطأ": "httpr.NetworkError",
    "هتبر_ونسوبورتيد_بروتوكول": "httpr.UnsupportedProtocol",
    "هتبر_ينفاليد_URL": "httpr.InvalidURL",
}

HTTPR_CONSTS = {
    "هتبر_TYPE_تشيكينج": "httpr.TYPE_CHECKING",
    "هتبر_افتراضي_MAX_كونكورينسي": "httpr.DEFAULT_MAX_CONCURRENCY",
}

IMPORT_MODULES = ['httpr']
IMPORT_CHECK = r"(?<![\w.])(?:httpr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTPR_HELP = [
    "# httpr - مكتبة httpr للغة APL",
]

_HTTPR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _httpr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTPR_CONSTS:
        return HTTPR_CONSTS[word]
    if word in HTTPR_FUNCS:
        return HTTPR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTPR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTPR_TOKEN.sub(_httpr_replace, text)
