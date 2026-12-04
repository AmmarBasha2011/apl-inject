"""مولّد تلقائياً — مكتبة inject لـ APL.

مكتبة inject للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inject، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INJECT_FUNCS = {
    "ينجيكت_اتر": "inject.attr",
    "ينجيكت_امسح": "inject.clear",
    "ينجيكت_امسح_اند_كونفيجور": "inject.clear_and_configure",
    "ينجيكت_اوتوبارامس": "inject.autoparams",
    "ينجيكت_بارام": "inject.param",
    "ينجيكت_بارامس": "inject.params",
    "ينجيكت_بيندير": "inject.Binder",
    "ينجيكت_بيندير_بيند": "inject.Binder.bind",
    "ينجيكت_بيندير_بيند_إلى_بروفيدير": "inject.Binder.bind_to_provider",
    "ينجيكت_بيندير_بيند_إلى_كونستروكتور": "inject.Binder.bind_to_constructor",
    "ينجيكت_بيندير_ينستال": "inject.Binder.install",
    "ينجيكت_جلب_ينجيكتور": "inject.get_injector",
    "ينجيكت_جلب_ينجيكتور_ور_دي": "inject.get_injector_or_die",
    "ينجيكت_كونستروكتور_نوع_خطأ": "inject.ConstructorTypeError",
    "ينجيكت_كونفيجور": "inject.configure",
    "ينجيكت_كونفيجور_ونك": "inject.configure_once",
    "ينجيكت_هل_كونفيجوريد": "inject.is_configured",
    "ينجيكت_ينجيكتور": "inject.Injector",
    "ينجيكت_ينجيكتور_استثناء": "inject.InjectorException",
    "ينجيكت_ينجيكتور_جلب_ينستانك": "inject.Injector.get_instance",
    "ينجيكت_ينستانك": "inject.instance",
}

INJECT_CONSTS = {
}

IMPORT_MODULES = ['inject']
IMPORT_CHECK = r"(?<![\w.])(?:inject)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INJECT_HELP = [
    "# inject - مكتبة inject للغة APL",
]

_INJECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inject_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INJECT_CONSTS:
        return INJECT_CONSTS[word]
    if word in INJECT_FUNCS:
        return INJECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INJECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INJECT_TOKEN.sub(_inject_replace, text)
