"""مولّد تلقائياً — مكتبة pytest_circleci_coverage لـ APL.

مكتبة pytest_circleci_coverage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_circleci_coverage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_CIRCLECI_COVERAGE_FUNCS = {
    "بيتيست_سيركليسي_كوفيراج_بيتيست_ادوبتيون": "pytest_circleci_coverage.pytest_addoption",
    "بيتيست_سيركليسي_كوفيراج_بيتيست_رونتيست_سيتوب": "pytest_circleci_coverage.pytest_runtest_setup",
    "بيتيست_سيركليسي_كوفيراج_بيتيست_رونتيست_لوجريبورت": "pytest_circleci_coverage.pytest_runtest_logreport",
    "بيتيست_سيركليسي_كوفيراج_بيتيست_سيسيونستارت": "pytest_circleci_coverage.pytest_sessionstart",
    "بيتيست_سيركليسي_كوفيراج_بيتيست_سيسيونفينيش": "pytest_circleci_coverage.pytest_sessionfinish",
}

PYTEST_CIRCLECI_COVERAGE_CONSTS = {
}

IMPORT_MODULES = ['pytest_circleci_coverage']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_circleci_coverage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_CIRCLECI_COVERAGE_HELP = [
    "# pytest_circleci_coverage - مكتبة pytest_circleci_coverage للغة APL",
]

_PYTEST_CIRCLECI_COVERAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_circleci_coverage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_CIRCLECI_COVERAGE_CONSTS:
        return PYTEST_CIRCLECI_COVERAGE_CONSTS[word]
    if word in PYTEST_CIRCLECI_COVERAGE_FUNCS:
        return PYTEST_CIRCLECI_COVERAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_CIRCLECI_COVERAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_CIRCLECI_COVERAGE_TOKEN.sub(_pytest_circleci_coverage_replace, text)
