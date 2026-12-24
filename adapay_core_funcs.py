"""مولّد تلقائياً — مكتبة adapay_core لـ APL.

مكتبة adapay_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adapay_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPAY_CORE_FUNCS = {
    "ادابي_كور_ابي_ريكويست_ابي_ريكويست": "adapay_core.api_request.ApiRequest",
    "ادابي_كور_ابي_ريكويست_ابي_ريكويست_بوست": "adapay_core.api_request.ApiRequest.post",
    "ادابي_كور_ابي_ريكويست_ابي_ريكويست_بويلد": "adapay_core.api_request.ApiRequest.build",
    "ادابي_كور_ابي_ريكويست_ابي_ريكويست_جلب": "adapay_core.api_request.ApiRequest.get",
    "ادابي_كور_بارام_هاندلير_اسحب_يمبتي_قيمة": "adapay_core.param_handler.pop_empty_value",
    "ادابي_كور_بارام_هاندلير_اقرأ_ملف": "adapay_core.param_handler.read_file",
    "ادابي_كور_بارام_هاندلير_جلب_بلين_نص": "adapay_core.param_handler.get_plain_text",
    "ادابي_كور_رسا_وتيلس_أضف_بدء_نهاية": "adapay_core.rsa_utils.add_start_end",
    "ادابي_كور_رسا_وتيلس_رسا_ديسيجن": "adapay_core.rsa_utils.rsa_design",
    "ادابي_كور_رسا_وتيلس_رسا_سيجن": "adapay_core.rsa_utils.rsa_sign",
    "ادابي_كور_رسا_وتيلس_رسا_لونج_ديكريبت": "adapay_core.rsa_utils.rsa_long_decrypt",
    "ادابي_كور_رسا_وتيلس_رسا_لونج_ينكريبت": "adapay_core.rsa_utils.rsa_long_encrypt",
    "ادابي_كور_رسا_وتيلس_فيل_بريفات_مفتاح_ماركير": "adapay_core.rsa_utils.fill_private_key_marker",
    "ادابي_كور_رسا_وتيلس_فيل_بوبليك_مفتاح_ماركير": "adapay_core.rsa_utils.fill_public_key_marker",
    "ادابي_كور_سجل_وتيل_سجل_خطأ": "adapay_core.log_util.log_error",
    "ادابي_كور_سجل_وتيل_سجل_معلومات": "adapay_core.log_util.log_info",
    "ادابي_كور_سجل_وتيل_سجل_وارنينج": "adapay_core.log_util.log_warning",
}

ADAPAY_CORE_CONSTS = {
}

IMPORT_MODULES = ['adapay_core', 'adapay_core.api_request', 'adapay_core.log_util', 'adapay_core.param_handler', 'adapay_core.rsa_utils']
IMPORT_CHECK = r"(?<![\w.])(?:adapay_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPAY_CORE_HELP = [
    "# adapay_core - مكتبة adapay_core للغة APL",
]

_ADAPAY_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adapay_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPAY_CORE_CONSTS:
        return ADAPAY_CORE_CONSTS[word]
    if word in ADAPAY_CORE_FUNCS:
        return ADAPAY_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPAY_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPAY_CORE_TOKEN.sub(_adapay_core_replace, text)
