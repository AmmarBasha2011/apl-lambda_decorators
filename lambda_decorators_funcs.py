"""مولّد تلقائياً — مكتبة lambda_decorators لـ APL.

مكتبة lambda_decorators للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lambda_decorators، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAMBDA_DECORATORS_FUNCS = {
    "لامبدا_ديكوراتورس_اسينك_هاندلير": "lambda_decorators.async_handler",
    "لامبدا_ديكوراتورس_بعد": "lambda_decorators.after",
    "لامبدا_ديكوراتورس_جسون_ستشيما_فاليداتور": "lambda_decorators.json_schema_validator",
    "لامبدا_ديكوراتورس_جسون_هتب_ريسب": "lambda_decorators.json_http_resp",
    "لامبدا_ديكوراتورس_حمّل_جسون_بودي": "lambda_decorators.load_json_body",
    "لامبدا_ديكوراتورس_حمّل_ورلينكوديد_بودي": "lambda_decorators.load_urlencoded_body",
    "لامبدا_ديكوراتورس_سم_باراميتير_ستور": "lambda_decorators.ssm_parameter_store",
    "لامبدا_ديكوراتورس_سيكريت_ماناجير": "lambda_decorators.secret_manager",
    "لامبدا_ديكوراتورس_سيكريتس_ماناجير": "lambda_decorators.secrets_manager",
    "لامبدا_ديكوراتورس_عند_استثناء": "lambda_decorators.on_exception",
    "لامبدا_ديكوراتورس_فرّغ_جسون_بودي": "lambda_decorators.dump_json_body",
    "لامبدا_ديكوراتورس_قبل": "lambda_decorators.before",
    "لامبدا_ديكوراتورس_كورس_هيديرس": "lambda_decorators.cors_headers",
    "لامبدا_ديكوراتورس_لامبدا_مزخرف": "lambda_decorators.LambdaDecorator",
    "لامبدا_ديكوراتورس_لامبدا_مزخرف_بعد": "lambda_decorators.LambdaDecorator.after",
    "لامبدا_ديكوراتورس_لامبدا_مزخرف_عند_استثناء": "lambda_decorators.LambdaDecorator.on_exception",
    "لامبدا_ديكوراتورس_لامبدا_مزخرف_قبل": "lambda_decorators.LambdaDecorator.before",
    "لامبدا_ديكوراتورس_نو_إعادة_محاولة_عند_فيلور": "lambda_decorators.no_retry_on_failure",
}

LAMBDA_DECORATORS_CONSTS = {
}

IMPORT_MODULES = ['lambda_decorators']
IMPORT_CHECK = r"(?<![\w.])(?:lambda_decorators)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAMBDA_DECORATORS_HELP = [
    "# lambda_decorators - مكتبة lambda_decorators للغة APL",
]

_LAMBDA_DECORATORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lambda_decorators_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAMBDA_DECORATORS_CONSTS:
        return LAMBDA_DECORATORS_CONSTS[word]
    if word in LAMBDA_DECORATORS_FUNCS:
        return LAMBDA_DECORATORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAMBDA_DECORATORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAMBDA_DECORATORS_TOKEN.sub(_lambda_decorators_replace, text)
