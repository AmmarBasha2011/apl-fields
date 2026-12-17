"""مولّد تلقائياً — مكتبة fields لـ APL.

مكتبة fields للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fields، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FIELDS_FUNCS = {
    "فيلدس_سلوتس_كلاس_سيلير": "fields.slots_class_sealer",
    "فيلدس_صف_سيلير": "fields.tuple_sealer",
    "فيلدس_فاكتوري": "fields.factory",
    "فيلدس_كلاس_سيلير": "fields.class_sealer",
    "فيلدس_ماك_ينيت_فونك": "fields.make_init_func",
    "فيلدس_ناميسباك": "fields.Namespace",
    "فيلدس_يكستراس_ريجيكس_فاليداتيون_سيلير": "fields.extras.regex_validation_sealer",
    "فيلدس_يكستراس_فاليداتيون_خطأ": "fields.extras.ValidationError",
}

FIELDS_CONSTS = {
    "فيلدس_PY2": "fields.PY2",
}

IMPORT_MODULES = ['fields', 'fields.extras']
IMPORT_CHECK = r"(?<![\w.])(?:fields)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FIELDS_HELP = [
    "# fields - مكتبة fields للغة APL",
]

_FIELDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fields_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FIELDS_CONSTS:
        return FIELDS_CONSTS[word]
    if word in FIELDS_FUNCS:
        return FIELDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FIELDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FIELDS_TOKEN.sub(_fields_replace, text)
