"""مولّد تلقائياً — مكتبة wurlitzer لـ APL.

مكتبة wurlitzer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wurlitzer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WURLITZER_FUNCS = {
    "ورليتزير_إيقاف_سيس_بيبيس": "wurlitzer.stop_sys_pipes",
    "ورليتزير_بيبيس": "wurlitzer.pipes",
    "ورليتزير_حمّل_يبيثون_يكستينسيون": "wurlitzer.load_ipython_extension",
    "ورليتزير_دوب_2": "wurlitzer.dup2",
    "ورليتزير_سيس_بيبيس": "wurlitzer.sys_pipes",
    "ورليتزير_سيس_بيبيس_فوريفير": "wurlitzer.sys_pipes_forever",
    "ورليتزير_ورليتزير": "wurlitzer.Wurlitzer",
    "ورليتزير_ونلود_يبيثون_يكستينسيون": "wurlitzer.unload_ipython_extension",
}

WURLITZER_CONSTS = {
    "ورليتزير_F_GETFL": "wurlitzer.F_GETFL",
    "ورليتزير_F_SETFL": "wurlitzer.F_SETFL",
    "ورليتزير_F_جيتبيب_SZ": "wurlitzer.F_GETPIPE_SZ",
    "ورليتزير_F_سيتبيب_SZ": "wurlitzer.F_SETPIPE_SZ",
    "ورليتزير_PIPE": "wurlitzer.PIPE",
    "ورليتزير_ستداوت": "wurlitzer.STDOUT",
}

IMPORT_MODULES = ['wurlitzer']
IMPORT_CHECK = r"(?<![\w.])(?:wurlitzer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WURLITZER_HELP = [
    "# wurlitzer - مكتبة wurlitzer للغة APL",
]

_WURLITZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wurlitzer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WURLITZER_CONSTS:
        return WURLITZER_CONSTS[word]
    if word in WURLITZER_FUNCS:
        return WURLITZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WURLITZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WURLITZER_TOKEN.sub(_wurlitzer_replace, text)
