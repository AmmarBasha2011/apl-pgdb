"""مولّد تلقائياً — مكتبة pgdb لـ APL.

مكتبة pgdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGDB_FUNCS = {
    "بجدب_بجدب_بجدب_خطأ": "pgdb.pgdb.PgdbError",
    "بجدب_بجدب_رو": "pgdb.pgdb.Row",
    "بجدب_بجدب_كونيكتيون": "pgdb.pgdb.Connection",
    "بجدب_بجدب_كونيكتيون_أغلق": "pgdb.pgdb.Connection.close",
    "بجدب_بجدب_كونيكتيون_جلب": "pgdb.pgdb.Connection.get",
    "بجدب_بجدب_كونيكتيون_رولباك": "pgdb.pgdb.Connection.rollback",
    "بجدب_بجدب_كونيكتيون_كان_إعادة_محاولة": "pgdb.pgdb.Connection.can_retry",
    "بجدب_بجدب_كونيكتيون_كورسور": "pgdb.pgdb.Connection.cursor",
    "بجدب_بجدب_كونيكتيون_كوميت": "pgdb.pgdb.Connection.commit",
    "بجدب_بجدب_كونيكتيون_كويري": "pgdb.pgdb.Connection.query",
    "بجدب_بجدب_كونيكتيون_يكسيكوت": "pgdb.pgdb.Connection.execute",
    "بجدب_بجدب_كونيكتيون_يكسيكوتيماني": "pgdb.pgdb.Connection.executemany",
    "بجدب_بجدب_كونيكتيون_ينسور_كونيكتيد": "pgdb.pgdb.Connection.ensure_connected",
}

PGDB_CONSTS = {
}

IMPORT_MODULES = ['pgdb', 'pgdb.pgdb']
IMPORT_CHECK = r"(?<![\w.])(?:pgdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGDB_HELP = [
    "# pgdb - مكتبة pgdb للغة APL",
]

_PGDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGDB_CONSTS:
        return PGDB_CONSTS[word]
    if word in PGDB_FUNCS:
        return PGDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGDB_TOKEN.sub(_pgdb_replace, text)
