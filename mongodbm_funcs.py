"""مولّد تلقائياً — مكتبة mongodbm لـ APL.

مكتبة mongodbm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mongodbm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONGODBM_FUNCS = {
    "مونجودبم_مين_افتح": "mongodbm.main.open",
    "مونجودبم_مين_مونجو_DBM": "mongodbm.main.MongoDBM",
    "مونجودبم_مين_مونجو_DBM_أغلق": "mongodbm.main.MongoDBM.close",
    "مونجودبم_مين_مونجو_DBM_امسح": "mongodbm.main.MongoDBM.clear",
    "مونجودبم_مين_مونجو_DBM_جلب": "mongodbm.main.MongoDBM.get",
    "مونجودبم_مين_مونجو_DBM_حدّث": "mongodbm.main.MongoDBM.update",
    "مونجودبم_مين_مونجو_DBM_عناصر": "mongodbm.main.MongoDBM.items",
    "مونجودبم_مين_مونجو_DBM_قيم": "mongodbm.main.MongoDBM.values",
    "مونجودبم_مين_مونجو_DBM_مفاتيح": "mongodbm.main.MongoDBM.keys",
    "مونجودبم_وتيلس_أسقط_فهرس": "mongodbm.utils.drop_index",
    "مونجودبم_وتيلس_حدّث_تشونكس_تاريخ": "mongodbm.utils.update_chunks_date",
    "مونجودبم_وتيلس_ضبط_عنصر": "mongodbm.utils.set_item",
    "مونجودبم_وتيلس_ضبط_ينديكسيس": "mongodbm.utils.set_indexes",
}

MONGODBM_CONSTS = {
}

IMPORT_MODULES = ['mongodbm', 'mongodbm.main', 'mongodbm.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mongodbm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONGODBM_HELP = [
    "# mongodbm - مكتبة mongodbm للغة APL",
]

_MONGODBM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mongodbm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONGODBM_CONSTS:
        return MONGODBM_CONSTS[word]
    if word in MONGODBM_FUNCS:
        return MONGODBM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONGODBM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONGODBM_TOKEN.sub(_mongodbm_replace, text)
