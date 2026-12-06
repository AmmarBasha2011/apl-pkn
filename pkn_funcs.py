"""مولّد تلقائياً — مكتبة pkn لـ APL.

مكتبة pkn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pkn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PKN_FUNCS = {
    "بكن_بيدانتيك_باثس_جلب_يمبورت_مسار": "pkn.pydantic.paths.get_import_path",
    "بكن_بيدانتيك_باثس_سيرياليز_مسار_اس_نص": "pkn.pydantic.paths.serialize_path_as_string",
    "بكن_بيدانتيك_روتس_قائمة": "pkn.pydantic.roots.List",
    "بكن_بيدانتيك_روتس_قائمة_أدرج": "pkn.pydantic.roots.List.insert",
    "بكن_بيدانتيك_روتس_قائمة_ألحق": "pkn.pydantic.roots.List.append",
    "بكن_بيدانتيك_روتس_قائمة_احذف": "pkn.pydantic.roots.List.remove",
    "بكن_بيدانتيك_روتس_قائمة_اسحب": "pkn.pydantic.roots.List.pop",
    "بكن_بيدانتيك_روتس_قائمة_اعكس": "pkn.pydantic.roots.List.reverse",
    "بكن_بيدانتيك_روتس_قائمة_امسح": "pkn.pydantic.roots.List.clear",
    "بكن_بيدانتيك_روتس_قائمة_انسخ": "pkn.pydantic.roots.List.copy",
    "بكن_بيدانتيك_روتس_قائمة_رتّب": "pkn.pydantic.roots.List.sort",
    "بكن_بيدانتيك_روتس_قائمة_عدد": "pkn.pydantic.roots.List.count",
    "بكن_بيدانتيك_روتس_قائمة_فهرس": "pkn.pydantic.roots.List.index",
    "بكن_بيدانتيك_روتس_قائمة_مدّد": "pkn.pydantic.roots.List.extend",
    "بكن_بيدانتيك_روتس_قاموس": "pkn.pydantic.roots.Dict",
    "بكن_بيدانتيك_روتس_قاموس_اسحب": "pkn.pydantic.roots.Dict.pop",
    "بكن_بيدانتيك_روتس_قاموس_امسح": "pkn.pydantic.roots.Dict.clear",
    "بكن_بيدانتيك_روتس_قاموس_جلب": "pkn.pydantic.roots.Dict.get",
    "بكن_بيدانتيك_روتس_قاموس_عناصر": "pkn.pydantic.roots.Dict.items",
    "بكن_بيدانتيك_روتس_قاموس_قيم": "pkn.pydantic.roots.Dict.values",
    "بكن_بيدانتيك_روتس_قاموس_مفاتيح": "pkn.pydantic.roots.Dict.keys",
    "بكن_تسجيل_افتراضي": "pkn.logging.default",
    "بكن_تسجيل_جلب_سيمبل_لوجير": "pkn.logging.getSimpleLogger",
    "بكن_تسجيل_جلب_لوجير": "pkn.logging.getLogger",
    "بكن_تسجيل_ملف_هاندلير": "pkn.logging.FileHandler",
    "بكن_يمبورتير_كسول_ماك_كسول_جيتاتر": "pkn.importer.lazy.make_lazy_getattr",
    "بكن_ينفرا_جاورنالكتل_جاورنال_كتل": "pkn.infra.journalctl.JournalCtl",
    "بكن_ينفرا_كومون_حجم": "pkn.infra.common.Size",
    "بكن_ينفرا_كومون_كوانتيفيابل": "pkn.infra.common.Quantifiable",
    "بكن_ينفرا_كومون_وقت": "pkn.infra.common.Time",
}

PKN_CONSTS = {
}

IMPORT_MODULES = ['pkn', 'pkn.importer.lazy', 'pkn.infra.common', 'pkn.infra.journalctl', 'pkn.logging', 'pkn.pydantic.paths', 'pkn.pydantic.roots']
IMPORT_CHECK = r"(?<![\w.])(?:pkn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PKN_HELP = [
    "# pkn - مكتبة pkn للغة APL",
]

_PKN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pkn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PKN_CONSTS:
        return PKN_CONSTS[word]
    if word in PKN_FUNCS:
        return PKN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PKN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PKN_TOKEN.sub(_pkn_replace, text)
