"""مولّد تلقائياً — مكتبة apiverve_iplookup لـ APL.

مكتبة apiverve_iplookup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_iplookup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_IPLOOKUP_FUNCS = {
    "ابيفيرف_يبلوكوب_ابي_كلينت_فاليداتيون_خطأ": "apiverve_iplookup.apiClient.ValidationError",
    "ابيفيرف_يبلوكوب_ابي_كلينت_يبلوكوب_API_كلينت": "apiverve_iplookup.apiClient.IplookupAPIClient",
    "ابيفيرف_يبلوكوب_ابي_كلينت_يبلوكوب_API_كلينت_أغلق": "apiverve_iplookup.apiClient.IplookupAPIClient.close",
    "ابيفيرف_يبلوكوب_ابي_كلينت_يبلوكوب_API_كلينت_خطأ": "apiverve_iplookup.apiClient.IplookupAPIClientError",
    "ابيفيرف_يبلوكوب_ابي_كلينت_يبلوكوب_API_كلينت_يكسيكوت": "apiverve_iplookup.apiClient.IplookupAPIClient.execute",
    "ابيفيرف_يبلوكوب_يكسيبتيونس_يبلوكوب_IP_لوكوب_API_خطأ": "apiverve_iplookup.exceptions.IplookupIPLookupAPIError",
}

APIVERVE_IPLOOKUP_CONSTS = {
}

IMPORT_MODULES = ['apiverve_iplookup', 'apiverve_iplookup.apiClient', 'apiverve_iplookup.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_iplookup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_IPLOOKUP_HELP = [
    "# apiverve_iplookup - مكتبة apiverve_iplookup للغة APL",
]

_APIVERVE_IPLOOKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_iplookup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_IPLOOKUP_CONSTS:
        return APIVERVE_IPLOOKUP_CONSTS[word]
    if word in APIVERVE_IPLOOKUP_FUNCS:
        return APIVERVE_IPLOOKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_IPLOOKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_IPLOOKUP_TOKEN.sub(_apiverve_iplookup_replace, text)
