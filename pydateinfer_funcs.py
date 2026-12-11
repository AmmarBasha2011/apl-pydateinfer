"""مولّد تلقائياً — مكتبة pydateinfer لـ APL.

مكتبة dateinfer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dateinfer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDATEINFER_FUNCS = {
    "داتينفير_تاريخ_يليمينتس_AMPM": "dateinfer.date_elements.AMPM",
    "داتينفير_تاريخ_يليمينتس_AMPM_هل_طابق": "dateinfer.date_elements.AMPM.is_match",
    "داتينفير_تاريخ_يليمينتس_AMPM_هل_نوميريكال": "dateinfer.date_elements.AMPM.is_numerical",
    "داتينفير_تاريخ_يليمينتس_UTC_وفسيت": "dateinfer.date_elements.UTCOffset",
    "داتينفير_تاريخ_يليمينتس_UTC_وفسيت_هل_طابق": "dateinfer.date_elements.UTCOffset.is_match",
    "داتينفير_تاريخ_يليمينتس_UTC_وفسيت_هل_نوميريكال": "dateinfer.date_elements.UTCOffset.is_numerical",
    "داتينفير_تاريخ_يليمينتس_تاريخ_يليمينت": "dateinfer.date_elements.DateElement",
    "داتينفير_تاريخ_يليمينتس_تاريخ_يليمينت_هل_نوميريكال": "dateinfer.date_elements.DateElement.is_numerical",
    "داتينفير_تاريخ_يليمينتس_تيميزون": "dateinfer.date_elements.Timezone",
    "داتينفير_تاريخ_يليمينتس_تيميزون_هل_طابق": "dateinfer.date_elements.Timezone.is_match",
    "داتينفير_تاريخ_يليمينتس_تيميزون_هل_نوميريكال": "dateinfer.date_elements.Timezone.is_numerical",
    "داتينفير_تاريخ_يليمينتس_ثانية": "dateinfer.date_elements.Second",
    "داتينفير_تاريخ_يليمينتس_ثانية_هل_طابق": "dateinfer.date_elements.Second.is_match",
    "داتينفير_تاريخ_يليمينتس_ثانية_هل_نوميريكال": "dateinfer.date_elements.Second.is_numerical",
    "داتينفير_تاريخ_يليمينتس_دقيقة": "dateinfer.date_elements.Minute",
    "داتينفير_تاريخ_يليمينتس_دقيقة_هل_طابق": "dateinfer.date_elements.Minute.is_match",
    "داتينفير_تاريخ_يليمينتس_دقيقة_هل_نوميريكال": "dateinfer.date_elements.Minute.is_numerical",
    "داتينفير_تاريخ_يليمينتس_ساعة_12": "dateinfer.date_elements.Hour12",
    "داتينفير_تاريخ_يليمينتس_ساعة_12_هل_طابق": "dateinfer.date_elements.Hour12.is_match",
    "داتينفير_تاريخ_يليمينتس_ساعة_12_هل_نوميريكال": "dateinfer.date_elements.Hour12.is_numerical",
    "داتينفير_تاريخ_يليمينتس_ساعة_24": "dateinfer.date_elements.Hour24",
    "داتينفير_تاريخ_يليمينتس_ساعة_24_هل_طابق": "dateinfer.date_elements.Hour24.is_match",
    "داتينفير_تاريخ_يليمينتس_ساعة_24_هل_نوميريكال": "dateinfer.date_elements.Hour24.is_numerical",
    "داتينفير_تاريخ_يليمينتس_سنة_2": "dateinfer.date_elements.Year2",
    "داتينفير_تاريخ_يليمينتس_سنة_2_هل_طابق": "dateinfer.date_elements.Year2.is_match",
    "داتينفير_تاريخ_يليمينتس_سنة_2_هل_نوميريكال": "dateinfer.date_elements.Year2.is_numerical",
    "داتينفير_تاريخ_يليمينتس_سنة_4": "dateinfer.date_elements.Year4",
    "داتينفير_تاريخ_يليمينتس_سنة_4_هل_طابق": "dateinfer.date_elements.Year4.is_match",
    "داتينفير_تاريخ_يليمينتس_سنة_4_هل_نوميريكال": "dateinfer.date_elements.Year4.is_numerical",
    "داتينفير_تاريخ_يليمينتس_شهر_نص_شورت": "dateinfer.date_elements.MonthTextShort",
    "داتينفير_تاريخ_يليمينتس_شهر_نص_شورت_هل_طابق": "dateinfer.date_elements.MonthTextShort.is_match",
    "داتينفير_تاريخ_يليمينتس_شهر_نص_شورت_هل_نوميريكال": "dateinfer.date_elements.MonthTextShort.is_numerical",
    "داتينفير_تاريخ_يليمينتس_شهر_نص_لونج": "dateinfer.date_elements.MonthTextLong",
    "داتينفير_تاريخ_يليمينتس_شهر_نص_لونج_هل_طابق": "dateinfer.date_elements.MonthTextLong.is_match",
    "داتينفير_تاريخ_يليمينتس_شهر_نص_لونج_هل_نوميريكال": "dateinfer.date_elements.MonthTextLong.is_numerical",
    "داتينفير_تاريخ_يليمينتس_شهر_نوم": "dateinfer.date_elements.MonthNum",
    "داتينفير_تاريخ_يليمينتس_شهر_نوم_هل_طابق": "dateinfer.date_elements.MonthNum.is_match",
    "داتينفير_تاريخ_يليمينتس_شهر_نوم_هل_نوميريكال": "dateinfer.date_elements.MonthNum.is_numerical",
    "داتينفير_تاريخ_يليمينتس_فيلير": "dateinfer.date_elements.Filler",
    "داتينفير_تاريخ_يليمينتس_فيلير_هل_طابق": "dateinfer.date_elements.Filler.is_match",
    "داتينفير_تاريخ_يليمينتس_فيلير_هل_نوميريكال": "dateinfer.date_elements.Filler.is_numerical",
    "داتينفير_تاريخ_يليمينتس_ويكدي_شورت": "dateinfer.date_elements.WeekdayShort",
    "داتينفير_تاريخ_يليمينتس_ويكدي_شورت_هل_طابق": "dateinfer.date_elements.WeekdayShort.is_match",
    "داتينفير_تاريخ_يليمينتس_ويكدي_شورت_هل_نوميريكال": "dateinfer.date_elements.WeekdayShort.is_numerical",
    "داتينفير_تاريخ_يليمينتس_ويكدي_لونج": "dateinfer.date_elements.WeekdayLong",
    "داتينفير_تاريخ_يليمينتس_ويكدي_لونج_هل_طابق": "dateinfer.date_elements.WeekdayLong.is_match",
    "داتينفير_تاريخ_يليمينتس_يوم_من_شهر": "dateinfer.date_elements.DayOfMonth",
    "داتينفير_تاريخ_يليمينتس_يوم_من_شهر_هل_طابق": "dateinfer.date_elements.DayOfMonth.is_match",
    "داتينفير_تاريخ_يليمينتس_يوم_من_شهر_هل_نوميريكال": "dateinfer.date_elements.DayOfMonth.is_numerical",
    "داتينفير_روليبروك_اكتيون_كلاوس": "dateinfer.ruleproc.ActionClause",
    "داتينفير_روليبروك_اكتيون_كلاوس_اكت": "dateinfer.ruleproc.ActionClause.act",
    "داتينفير_روليبروك_التالي": "dateinfer.ruleproc.Next",
    "داتينفير_روليبروك_التالي_هل_صحيح": "dateinfer.ruleproc.Next.is_true",
    "داتينفير_روليبروك_اند": "dateinfer.ruleproc.And",
    "داتينفير_روليبروك_اند_هل_صحيح": "dateinfer.ruleproc.And.is_true",
    "داتينفير_روليبروك_تسلسل": "dateinfer.ruleproc.Sequence",
    "داتينفير_روليبروك_تسلسل_جد": "dateinfer.ruleproc.Sequence.find",
    "داتينفير_روليبروك_تسلسل_طابق": "dateinfer.ruleproc.Sequence.match",
    "داتينفير_روليبروك_تسلسل_هل_صحيح": "dateinfer.ruleproc.Sequence.is_true",
    "داتينفير_روليبروك_دوبليكات": "dateinfer.ruleproc.Duplicate",
    "داتينفير_روليبروك_دوبليكات_هل_صحيح": "dateinfer.ruleproc.Duplicate.is_true",
    "داتينفير_روليبروك_سواب": "dateinfer.ruleproc.Swap",
    "داتينفير_روليبروك_سواب_اكت": "dateinfer.ruleproc.Swap.act",
    "داتينفير_روليبروك_سواب_تسلسل": "dateinfer.ruleproc.SwapSequence",
    "داتينفير_روليبروك_سواب_تسلسل_اكت": "dateinfer.ruleproc.SwapSequence.act",
    "داتينفير_روليبروك_سواب_دوبليكات_وهير_تسلسل_نوت": "dateinfer.ruleproc.SwapDuplicateWhereSequenceNot",
    "داتينفير_روليبروك_سواب_دوبليكات_وهير_تسلسل_نوت_اكت": "dateinfer.ruleproc.SwapDuplicateWhereSequenceNot.act",
    "داتينفير_روليبروك_شرط_كلاوس": "dateinfer.ruleproc.ConditionClause",
    "داتينفير_روليبروك_شرط_كلاوس_هل_صحيح": "dateinfer.ruleproc.ConditionClause.is_true",
    "داتينفير_روليبروك_كيب_وريجينال": "dateinfer.ruleproc.KeepOriginal",
    "داتينفير_روليبروك_يحتوي": "dateinfer.ruleproc.Contains",
    "داتينفير_روليبروك_يحتوي_هل_صحيح": "dateinfer.ruleproc.Contains.is_true",
    "داتينفير_روليبروك_يف": "dateinfer.ruleproc.If",
    "داتينفير_روليبروك_يف_يكسيكوت": "dateinfer.ruleproc.If.execute",
}

PYDATEINFER_CONSTS = {
}

IMPORT_MODULES = ['dateinfer', 'dateinfer.date_elements', 'dateinfer.infer', 'dateinfer.ruleproc']
IMPORT_CHECK = r"(?<![\w.])(?:dateinfer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDATEINFER_HELP = [
    "# pydateinfer - مكتبة dateinfer للغة APL",
]

_PYDATEINFER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydateinfer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDATEINFER_CONSTS:
        return PYDATEINFER_CONSTS[word]
    if word in PYDATEINFER_FUNCS:
        return PYDATEINFER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDATEINFER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDATEINFER_TOKEN.sub(_pydateinfer_replace, text)
