"""مولّد تلقائياً — مكتبة dataexplorebetter لـ APL.

مكتبة dataExploreBetter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataExploreBetter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAEXPLOREBETTER_FUNCS = {
    "بيانات_يكسبلور_بيتير_بويلدير_بويلدير": "dataExploreBetter.builder.Builder",
    "بيانات_يكسبلور_بيتير_بويلدير_بويلدير_جلب_يكسبلورير": "dataExploreBetter.builder.Builder.getExplorer",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_بيانات_يكسبلورير": "dataExploreBetter.dataExplorer.DataExplorer",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_بيانات_يكسبلورير_دراو": "dataExploreBetter.dataExplorer.DataExplorer.draw",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_بيانات_يكسبلورير_دراو_ينيت": "dataExploreBetter.dataExplorer.DataExplorer.drawInit",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_بيانات_يكسبلورير_هيد_نان": "dataExploreBetter.dataExplorer.DataExplorer.hideNan",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_كاتيجوري_يكسبلورير": "dataExploreBetter.dataExplorer.CategoryExplorer",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_كاتيجوري_يكسبلورير_دراو": "dataExploreBetter.dataExplorer.CategoryExplorer.draw",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_كاتيجوري_يكسبلورير_هيد_نان": "dataExploreBetter.dataExplorer.CategoryExplorer.hideNan",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_نص_يكسبلورير": "dataExploreBetter.dataExplorer.StringExplorer",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_نص_يكسبلورير_دراو": "dataExploreBetter.dataExplorer.StringExplorer.draw",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_نص_يكسبلورير_هيد_نان": "dataExploreBetter.dataExplorer.StringExplorer.hideNan",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_نوميريك_يكسبلورير": "dataExploreBetter.dataExplorer.NumericExplorer",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_نوميريك_يكسبلورير_دراو": "dataExploreBetter.dataExplorer.NumericExplorer.draw",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_نوميريك_يكسبلورير_هيد_نان": "dataExploreBetter.dataExplorer.NumericExplorer.hideNan",
    "بيانات_يكسبلور_بيتير_بيانات_يكسبلورير_وتيل": "dataExploreBetter.dataExplorer.Util",
    "بيانات_يكسبلور_بيتير_ديريكتور_ديريكتور": "dataExploreBetter.director.Director",
    "بيانات_يكسبلور_بيتير_ديريكتور_ديريكتور_بلوت": "dataExploreBetter.director.Director.plot",
    "بيانات_يكسبلور_بيتير_ديريكتور_ديريكتور_وبيرات_ميسينج": "dataExploreBetter.director.Director.OperateMissing",
}

DATAEXPLOREBETTER_CONSTS = {
}

IMPORT_MODULES = ['dataExploreBetter', 'dataExploreBetter.builder', 'dataExploreBetter.dataExplorer', 'dataExploreBetter.director']
IMPORT_CHECK = r"(?<![\w.])(?:dataExploreBetter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAEXPLOREBETTER_HELP = [
    "# dataexplorebetter - مكتبة dataExploreBetter للغة APL",
]

_DATAEXPLOREBETTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataexplorebetter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAEXPLOREBETTER_CONSTS:
        return DATAEXPLOREBETTER_CONSTS[word]
    if word in DATAEXPLOREBETTER_FUNCS:
        return DATAEXPLOREBETTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAEXPLOREBETTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAEXPLOREBETTER_TOKEN.sub(_dataexplorebetter_replace, text)
