"""مولّد تلقائياً — مكتبة tokencost لـ APL.

مكتبة tokencost للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tokencost، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOKENCOST_FUNCS = {
    "توكينكوست_كوستس_جلب_انثروبيك_توكين_عدد": "tokencost.costs.get_anthropic_token_count",
    "توكينكوست_كوستس_ريجيستير_موديل_باتيرن": "tokencost.costs.register_model_pattern",
    "توكينكوست_كوستس_ستريب_فت_موديل_اسم": "tokencost.costs.strip_ft_model_name",
    "توكينكوست_كوستس_عدد_ميساج_توكينس": "tokencost.costs.count_message_tokens",
    "توكينكوست_كوستس_عدد_نص_توكينس": "tokencost.costs.count_string_tokens",
    "توكينكوست_كوستس_كالكولات_برومبت_كوست": "tokencost.costs.calculate_prompt_cost",
    "توكينكوست_كوستس_كالكولات_كل_كوستس_اند_توكينس": "tokencost.costs.calculate_all_costs_and_tokens",
    "توكينكوست_كوستس_كالكولات_كوست_حسب_توكينس": "tokencost.costs.calculate_cost_by_tokens",
    "توكينكوست_كوستس_كالكولات_كومبليتيون_كوست": "tokencost.costs.calculate_completion_cost",
    "توكينكوست_كوستس_كونفيجور_موديل": "tokencost.costs.configure_model",
    "توكينكوست_كونستانتس_حدّث_توكين_كوستس": "tokencost.constants.update_token_costs",
    "توكينكوست_كونستانتس_ريفريش_بريسيس": "tokencost.constants.refresh_prices",
    "توكينكوست_كونستانتس_فيتش_كوستس": "tokencost.constants.fetch_costs",
}

TOKENCOST_CONSTS = {
    "توكينكوست_كونستانتس_بريسيس_URL": "tokencost.constants.PRICES_URL",
}

IMPORT_MODULES = ['tokencost', 'tokencost.constants', 'tokencost.costs']
IMPORT_CHECK = r"(?<![\w.])(?:tokencost)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOKENCOST_HELP = [
    "# tokencost - مكتبة tokencost للغة APL",
]

_TOKENCOST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tokencost_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOKENCOST_CONSTS:
        return TOKENCOST_CONSTS[word]
    if word in TOKENCOST_FUNCS:
        return TOKENCOST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOKENCOST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOKENCOST_TOKEN.sub(_tokencost_replace, text)
