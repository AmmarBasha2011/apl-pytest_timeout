"""مولّد تلقائياً — مكتبة pytest_timeout لـ APL.

مكتبة pytest_timeout للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_timeout، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_TIMEOUT_FUNCS = {
    "بيتيست_مهلة_بيتيست_ادهوكس": "pytest_timeout.pytest_addhooks",
    "بيتيست_مهلة_بيتيست_ادوبتيون": "pytest_timeout.pytest_addoption",
    "بيتيست_مهلة_بيتيست_استثناء_ينتيراكت": "pytest_timeout.pytest_exception_interact",
    "بيتيست_مهلة_بيتيست_رونتيست_استدعاء": "pytest_timeout.pytest_runtest_call",
    "بيتيست_مهلة_بيتيست_رونتيست_بروتوكول": "pytest_timeout.pytest_runtest_protocol",
    "بيتيست_مهلة_بيتيست_ريبورت_هيدير": "pytest_timeout.pytest_report_header",
    "بيتيست_مهلة_بيتيست_كونفيجور": "pytest_timeout.pytest_configure",
    "بيتيست_مهلة_بيتيست_مهلة_ضبط_تيمير": "pytest_timeout.pytest_timeout_set_timer",
    "بيتيست_مهلة_بيتيست_مهلة_كانسيل_تيمير": "pytest_timeout.pytest_timeout_cancel_timer",
    "بيتيست_مهلة_بيتيست_ينتير_بدب": "pytest_timeout.pytest_enter_pdb",
    "بيتيست_مهلة_جلب_ينف_سيتينجس": "pytest_timeout.get_env_settings",
    "بيتيست_مهلة_سيتينجس": "pytest_timeout.Settings",
    "بيتيست_مهلة_فرّغ_ستاكس": "pytest_timeout.dump_stacks",
    "بيتيست_مهلة_مهلة_تيمير": "pytest_timeout.timeout_timer",
    "بيتيست_مهلة_مهلة_سيجالرم": "pytest_timeout.timeout_sigalrm",
    "بيتيست_مهلة_مهلة_هوكس": "pytest_timeout.TimeoutHooks",
    "بيتيست_مهلة_مهلة_هوكس_بيتيست_مهلة_ضبط_تيمير": "pytest_timeout.TimeoutHooks.pytest_timeout_set_timer",
    "بيتيست_مهلة_مهلة_هوكس_بيتيست_مهلة_كانسيل_تيمير": "pytest_timeout.TimeoutHooks.pytest_timeout_cancel_timer",
    "بيتيست_مهلة_هل_ديبوجينج": "pytest_timeout.is_debugging",
}

PYTEST_TIMEOUT_CONSTS = {
    "بيتيست_مهلة_FUNC_ONLY_DESC": "pytest_timeout.FUNC_ONLY_DESC",
    "بيتيست_مهلة_HAVE_سيجالرم": "pytest_timeout.HAVE_SIGALRM",
    "بيتيست_مهلة_افتراضي_ميثود": "pytest_timeout.DEFAULT_METHOD",
    "بيتيست_مهلة_بيتيست_فيلور_ميساج": "pytest_timeout.PYTEST_FAILURE_MESSAGE",
    "بيتيست_مهلة_ديسابل_ديبوجير_ديتيكتيون_DESC": "pytest_timeout.DISABLE_DEBUGGER_DETECTION_DESC",
    "بيتيست_مهلة_سوبريس_مهلة": "pytest_timeout.SUPPRESS_TIMEOUT",
    "بيتيست_مهلة_سيسيون_مهلة_DESC": "pytest_timeout.SESSION_TIMEOUT_DESC",
    "بيتيست_مهلة_مهلة_DESC": "pytest_timeout.TIMEOUT_DESC",
    "بيتيست_مهلة_ميثود_DESC": "pytest_timeout.METHOD_DESC",
}

IMPORT_MODULES = ['pytest_timeout']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_timeout)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_TIMEOUT_HELP = [
    "# pytest_timeout - مكتبة pytest_timeout للغة APL",
]

_PYTEST_TIMEOUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_timeout_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_TIMEOUT_CONSTS:
        return PYTEST_TIMEOUT_CONSTS[word]
    if word in PYTEST_TIMEOUT_FUNCS:
        return PYTEST_TIMEOUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_TIMEOUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_TIMEOUT_TOKEN.sub(_pytest_timeout_replace, text)
