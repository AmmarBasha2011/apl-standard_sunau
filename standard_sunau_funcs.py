"""مولّد تلقائياً — مكتبة standard_sunau لـ APL.

مكتبة sunau للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sunau، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STANDARD_SUNAU_FUNCS = {
    "سوناو_افتح": "sunau.open",
    "سوناو_او_اقرأ": "sunau.Au_read",
    "سوناو_او_اقرأ_أغلق": "sunau.Au_read.close",
    "سوناو_او_اقرأ_تيل": "sunau.Au_read.tell",
    "سوناو_او_اقرأ_جيتبارامس": "sunau.Au_read.getparams",
    "سوناو_او_اقرأ_جيتسامبويدث": "sunau.Au_read.getsampwidth",
    "سوناو_او_اقرأ_جيتفب": "sunau.Au_read.getfp",
    "سوناو_او_اقرأ_جيتفراميرات": "sunau.Au_read.getframerate",
    "سوناو_او_اقرأ_جيتكومبتيب": "sunau.Au_read.getcomptype",
    "سوناو_او_اقرأ_جيتكومبنام": "sunau.Au_read.getcompname",
    "سوناو_او_اقرأ_جيتمارك": "sunau.Au_read.getmark",
    "سوناو_او_اقرأ_جيتماركيرس": "sunau.Au_read.getmarkers",
    "سوناو_او_اقرأ_جيتنتشانيلس": "sunau.Au_read.getnchannels",
    "سوناو_او_اقرأ_جيتنفراميس": "sunau.Au_read.getnframes",
    "سوناو_او_اقرأ_ريدفراميس": "sunau.Au_read.readframes",
    "سوناو_او_اقرأ_ريويند": "sunau.Au_read.rewind",
    "سوناو_او_اقرأ_سيتبوس": "sunau.Au_read.setpos",
    "سوناو_او_اقرأ_ينيتفب": "sunau.Au_read.initfp",
    "سوناو_او_اكتب": "sunau.Au_write",
    "سوناو_او_اكتب_أغلق": "sunau.Au_write.close",
    "سوناو_او_اكتب_تيل": "sunau.Au_write.tell",
    "سوناو_او_اكتب_جيتبارامس": "sunau.Au_write.getparams",
    "سوناو_او_اكتب_جيتسامبويدث": "sunau.Au_write.getsampwidth",
    "سوناو_او_اكتب_جيتفراميرات": "sunau.Au_write.getframerate",
    "سوناو_او_اكتب_جيتكومبتيب": "sunau.Au_write.getcomptype",
    "سوناو_او_اكتب_جيتكومبنام": "sunau.Au_write.getcompname",
    "سوناو_او_اكتب_جيتنتشانيلس": "sunau.Au_write.getnchannels",
    "سوناو_او_اكتب_جيتنفراميس": "sunau.Au_write.getnframes",
    "سوناو_او_اكتب_سيتبارامس": "sunau.Au_write.setparams",
    "سوناو_او_اكتب_سيتسامبويدث": "sunau.Au_write.setsampwidth",
    "سوناو_او_اكتب_سيتفراميرات": "sunau.Au_write.setframerate",
    "سوناو_او_اكتب_سيتكومبتيب": "sunau.Au_write.setcomptype",
    "سوناو_او_اكتب_سيتنتشانيلس": "sunau.Au_write.setnchannels",
    "سوناو_او_اكتب_سيتنفراميس": "sunau.Au_write.setnframes",
    "سوناو_او_اكتب_وريتيفراميس": "sunau.Au_write.writeframes",
    "سوناو_او_اكتب_وريتيفراميسراو": "sunau.Au_write.writeframesraw",
    "سوناو_او_اكتب_ينيتفب": "sunau.Au_write.initfp",
    "سوناو_خطأ": "sunau.Error",
}

STANDARD_SUNAU_CONSTS = {
    "سوناو_AUDIO_FILE_MAGIC": "sunau.AUDIO_FILE_MAGIC",
    "سوناو_AUDIO_FILE_ينكودينج_ADPCM_G721": "sunau.AUDIO_FILE_ENCODING_ADPCM_G721",
    "سوناو_AUDIO_FILE_ينكودينج_ADPCM_G722": "sunau.AUDIO_FILE_ENCODING_ADPCM_G722",
    "سوناو_AUDIO_FILE_ينكودينج_ADPCM_G723_3": "sunau.AUDIO_FILE_ENCODING_ADPCM_G723_3",
    "سوناو_AUDIO_FILE_ينكودينج_ADPCM_G723_5": "sunau.AUDIO_FILE_ENCODING_ADPCM_G723_5",
    "سوناو_AUDIO_FILE_ينكودينج_ALAW_8": "sunau.AUDIO_FILE_ENCODING_ALAW_8",
    "سوناو_AUDIO_FILE_ينكودينج_FLOAT": "sunau.AUDIO_FILE_ENCODING_FLOAT",
    "سوناو_AUDIO_FILE_ينكودينج_MULAW_8": "sunau.AUDIO_FILE_ENCODING_MULAW_8",
    "سوناو_AUDIO_FILE_ينكودينج_داوبل": "sunau.AUDIO_FILE_ENCODING_DOUBLE",
    "سوناو_AUDIO_FILE_ينكودينج_لينير_16": "sunau.AUDIO_FILE_ENCODING_LINEAR_16",
    "سوناو_AUDIO_FILE_ينكودينج_لينير_24": "sunau.AUDIO_FILE_ENCODING_LINEAR_24",
    "سوناو_AUDIO_FILE_ينكودينج_لينير_32": "sunau.AUDIO_FILE_ENCODING_LINEAR_32",
    "سوناو_AUDIO_FILE_ينكودينج_لينير_8": "sunau.AUDIO_FILE_ENCODING_LINEAR_8",
    "سوناو_AUDIO_ونكنون_SIZE": "sunau.AUDIO_UNKNOWN_SIZE",
}

IMPORT_MODULES = ['sunau']
IMPORT_CHECK = r"(?<![\w.])(?:sunau)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STANDARD_SUNAU_HELP = [
    "# standard_sunau - مكتبة sunau للغة APL",
]

_STANDARD_SUNAU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _standard_sunau_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STANDARD_SUNAU_CONSTS:
        return STANDARD_SUNAU_CONSTS[word]
    if word in STANDARD_SUNAU_FUNCS:
        return STANDARD_SUNAU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STANDARD_SUNAU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STANDARD_SUNAU_TOKEN.sub(_standard_sunau_replace, text)
