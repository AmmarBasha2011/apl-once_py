"""مولّد تلقائياً — مكتبة once_py لـ APL.

مكتبة once للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية once، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONCE_PY_FUNCS = {
    "ونك_ونك": "once.once",
    "ونك_ونك_بير_كلاس": "once.once_per_class",
    "ونك_ونك_بير_كلاس_ويث_خيارات": "once.once_per_class.with_options",
    "ونك_ونك_بير_ينستانك": "once.once_per_instance",
    "ونك_ونك_بير_ينستانك_ونك_فاكتوري": "once.once_per_instance.once_factory",
    "ونك_ونك_بير_ينستانك_ويث_خيارات": "once.once_per_instance.with_options",
}

ONCE_PY_CONSTS = {
}

IMPORT_MODULES = ['once']
IMPORT_CHECK = r"(?<![\w.])(?:once)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONCE_PY_HELP = [
    "# once_py - مكتبة once للغة APL",
]

_ONCE_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _once_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONCE_PY_CONSTS:
        return ONCE_PY_CONSTS[word]
    if word in ONCE_PY_FUNCS:
        return ONCE_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONCE_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONCE_PY_TOKEN.sub(_once_py_replace, text)
