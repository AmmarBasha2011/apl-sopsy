"""مولّد تلقائياً — مكتبة sopsy لـ APL.

مكتبة sopsy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sopsy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOPSY_FUNCS = {
    "سوبسي_سوبسي_سوبس": "sopsy.sopsy.Sops",
    "سوبسي_سوبسي_سوبس_جلب": "sopsy.sopsy.Sops.get",
    "سوبسي_سوبسي_سوبس_دوّر": "sopsy.sopsy.Sops.rotate",
    "سوبسي_سوبسي_سوبس_ديكريبت": "sopsy.sopsy.Sops.decrypt",
    "سوبسي_سوبسي_سوبس_ينكريبت": "sopsy.sopsy.Sops.encrypt",
    "سوبسي_سوبسي_سوبسي_ين_اوت_نوع": "sopsy.sopsy.SopsyInOutType",
    "سوبسي_سوبسي_سوبسي_ينبوت_ساورك": "sopsy.sopsy.SopsyInputSource",
    "سوبسي_وتيلس_بويلد_إعداد": "sopsy.utils.build_config",
    "سوبسي_وتيلس_جد_سوبس_إعداد": "sopsy.utils.find_sops_config",
    "سوبسي_وتيلس_جلب_قاموس": "sopsy.utils.get_dict",
    "سوبسي_وتيلس_شغّل_كمد": "sopsy.utils.run_cmd",
    "سوبسي_يرورس_سوبسي_إعداد_نوت_فاوند_خطأ": "sopsy.errors.SopsyConfigNotFoundError",
    "سوبسي_يرورس_سوبسي_خطأ": "sopsy.errors.SopsyError",
    "سوبسي_يرورس_سوبسي_كوماند_فيليد_خطأ": "sopsy.errors.SopsyCommandFailedError",
    "سوبسي_يرورس_سوبسي_كوماند_نوت_فاوند_خطأ": "sopsy.errors.SopsyCommandNotFoundError",
    "سوبسي_يرورس_سوبسي_ونبارسابل_اوتباوت_نوع_خطأ": "sopsy.errors.SopsyUnparsableOutpoutTypeError",
}

SOPSY_CONSTS = {
}

IMPORT_MODULES = ['sopsy', 'sopsy.errors', 'sopsy.sopsy', 'sopsy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sopsy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOPSY_HELP = [
    "# sopsy - مكتبة sopsy للغة APL",
]

_SOPSY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sopsy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOPSY_CONSTS:
        return SOPSY_CONSTS[word]
    if word in SOPSY_FUNCS:
        return SOPSY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOPSY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOPSY_TOKEN.sub(_sopsy_replace, text)
