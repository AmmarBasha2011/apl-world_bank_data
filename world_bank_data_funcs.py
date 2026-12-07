"""مولّد تلقائياً — مكتبة world_bank_data لـ APL.

مكتبة world_bank_data للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية world_bank_data، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WORLD_BANK_DATA_FUNCS = {
    "ورلد_بانك_بيانات_ريكويست_WB_ريكويست_خطأ": "world_bank_data.request.WBRequestError",
    "ورلد_بانك_بيانات_ريكويست_اطوِ": "world_bank_data.request.collapse",
    "ورلد_بانك_بيانات_ريكويست_وب_جلب": "world_bank_data.request.wb_get",
    "ورلد_بانك_بيانات_ريكويست_وب_جلب_تابل": "world_bank_data.request.wb_get_table",
    "ورلد_بانك_بيانات_ريكويست_يكستراكت_بريفيريد_فيلد": "world_bank_data.request.extract_preferred_field",
    "ورلد_بانك_بيانات_كاونتري_جلب_كاونتريس": "world_bank_data.country.get_countries",
    "ورلد_بانك_بيانات_كاونتري_سيرتش_كاونتريس": "world_bank_data.country.search_countries",
    "ورلد_بانك_بيانات_وثيرس_جلب_توبيكس": "world_bank_data.others.get_topics",
    "ورلد_بانك_بيانات_وثيرس_جلب_ريجيونس": "world_bank_data.others.get_regions",
    "ورلد_بانك_بيانات_وثيرس_جلب_ساورسيس": "world_bank_data.others.get_sources",
    "ورلد_بانك_بيانات_وثيرس_جلب_ليندينجتيبيس": "world_bank_data.others.get_lendingtypes",
    "ورلد_بانك_بيانات_وثيرس_جلب_ينكوميليفيلس": "world_bank_data.others.get_incomelevels",
    "ورلد_بانك_بيانات_وثيرس_سيرتش_توبيكس": "world_bank_data.others.search_topics",
    "ورلد_بانك_بيانات_وثيرس_سيرتش_ريجيونس": "world_bank_data.others.search_regions",
    "ورلد_بانك_بيانات_وثيرس_سيرتش_ساورسيس": "world_bank_data.others.search_sources",
    "ورلد_بانك_بيانات_ينديكاتور_جلب_سيريس": "world_bank_data.indicator.get_series",
    "ورلد_بانك_بيانات_ينديكاتور_جلب_ينديكاتورس": "world_bank_data.indicator.get_indicators",
    "ورلد_بانك_بيانات_ينديكاتور_سيرتش_ينديكاتورس": "world_bank_data.indicator.search_indicators",
}

WORLD_BANK_DATA_CONSTS = {
    "ورلد_بانك_بيانات_ريكويست_WORLD_BANK_URL": "world_bank_data.request.WORLD_BANK_URL",
}

IMPORT_MODULES = ['world_bank_data', 'world_bank_data.country', 'world_bank_data.indicator', 'world_bank_data.others', 'world_bank_data.request', 'world_bank_data.search']
IMPORT_CHECK = r"(?<![\w.])(?:world_bank_data)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WORLD_BANK_DATA_HELP = [
    "# world_bank_data - مكتبة world_bank_data للغة APL",
]

_WORLD_BANK_DATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _world_bank_data_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WORLD_BANK_DATA_CONSTS:
        return WORLD_BANK_DATA_CONSTS[word]
    if word in WORLD_BANK_DATA_FUNCS:
        return WORLD_BANK_DATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WORLD_BANK_DATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WORLD_BANK_DATA_TOKEN.sub(_world_bank_data_replace, text)
