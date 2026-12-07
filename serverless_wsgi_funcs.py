"""مولّد تلقائياً — مكتبة serverless_wsgi لـ APL.

مكتبة serverless_wsgi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serverless_wsgi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SERVERLESS_WSGI_FUNCS = {
    "سيرفيرليس_وسجي_جلب_بودي_بايتات": "serverless_wsgi.get_body_bytes",
    "سيرفيرليس_وسجي_جلب_سكريبت_اسم": "serverless_wsgi.get_script_name",
    "سيرفيرليس_وسجي_جمّع_هيديرس": "serverless_wsgi.group_headers",
    "سيرفيرليس_وسجي_جينيرات_ريسبونس": "serverless_wsgi.generate_response",
    "سيرفيرليس_وسجي_ستريب_يكسبريس_جاتيوي_كويري_بارامس": "serverless_wsgi.strip_express_gateway_query_params",
    "سيرفيرليس_وسجي_سيتوب_ينفيرون_عناصر": "serverless_wsgi.setup_environ_items",
    "سيرفيرليس_وسجي_قسّم_هيديرس": "serverless_wsgi.split_headers",
    "سيرفيرليس_وسجي_كل_كاسينجس": "serverless_wsgi.all_casings",
    "سيرفيرليس_وسجي_هاندل_بيلود_ف_1": "serverless_wsgi.handle_payload_v1",
    "سيرفيرليس_وسجي_هاندل_بيلود_ف_2": "serverless_wsgi.handle_payload_v2",
    "سيرفيرليس_وسجي_هاندل_ريكويست": "serverless_wsgi.handle_request",
    "سيرفيرليس_وسجي_هاندل_لامبدا_ينتيجراتيون": "serverless_wsgi.handle_lambda_integration",
    "سيرفيرليس_وسجي_هل_الب_يفينت": "serverless_wsgi.is_alb_event",
    "سيرفيرليس_وسجي_ينكود_كويري_نص": "serverless_wsgi.encode_query_string",
}

SERVERLESS_WSGI_CONSTS = {
}

IMPORT_MODULES = ['serverless_wsgi']
IMPORT_CHECK = r"(?<![\w.])(?:serverless_wsgi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SERVERLESS_WSGI_HELP = [
    "# serverless_wsgi - مكتبة serverless_wsgi للغة APL",
]

_SERVERLESS_WSGI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _serverless_wsgi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SERVERLESS_WSGI_CONSTS:
        return SERVERLESS_WSGI_CONSTS[word]
    if word in SERVERLESS_WSGI_FUNCS:
        return SERVERLESS_WSGI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SERVERLESS_WSGI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SERVERLESS_WSGI_TOKEN.sub(_serverless_wsgi_replace, text)
