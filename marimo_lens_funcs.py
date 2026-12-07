"""مولّد تلقائياً — مكتبة marimo_lens لـ APL.

مكتبة marimo_lens للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marimo_lens، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARIMO_LENS_FUNCS = {
    "ماريمو_لينس_اجينت_أضف_لينس_سيل": "marimo_lens.agent.add_lens_cell",
    "ماريمو_لينس_اجينت_بلوجين": "marimo_lens.agent.plugin",
    "ماريمو_لينس_اجينت_ديسكوفير": "marimo_lens.agent.discover",
    "ماريمو_لينس_اجينت_سكيل": "marimo_lens.agent.skill",
    "ماريمو_لينس_اجينت_كونيكت": "marimo_lens.agent.connect",
    "ماريمو_لينس_اجينت_ماونتيد_لينس": "marimo_lens.agent.MountedLens",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_إيقاف_اكتيفيتي": "marimo_lens.agent.MountedLens.stop_activity",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_افتح_ريكويست": "marimo_lens.agent.MountedLens.open_request",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_بدء_اكتيفيتي": "marimo_lens.agent.MountedLens.start_activity",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_تشيك": "marimo_lens.agent.MountedLens.check",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_ريسولف": "marimo_lens.agent.MountedLens.resolve",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_ريفيل": "marimo_lens.agent.MountedLens.reveal",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_سيل_يماج": "marimo_lens.agent.MountedLens.cell_image",
    "ماريمو_لينس_اجينت_ماونتيد_لينس_كونتيكست": "marimo_lens.agent.MountedLens.context",
    "ماريمو_لينس_لينس_خطأ": "marimo_lens.LensError",
}

MARIMO_LENS_CONSTS = {
}

IMPORT_MODULES = ['marimo_lens', 'marimo_lens.agent']
IMPORT_CHECK = r"(?<![\w.])(?:marimo_lens)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARIMO_LENS_HELP = [
    "# marimo_lens - مكتبة marimo_lens للغة APL",
]

_MARIMO_LENS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marimo_lens_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARIMO_LENS_CONSTS:
        return MARIMO_LENS_CONSTS[word]
    if word in MARIMO_LENS_FUNCS:
        return MARIMO_LENS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARIMO_LENS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARIMO_LENS_TOKEN.sub(_marimo_lens_replace, text)
