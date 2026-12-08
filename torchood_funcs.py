"""مولّد تلقائياً — مكتبة torchood لـ APL.

مكتبة torchood للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية torchood، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TORCHOOD_FUNCS = {
    "تورتشود_موديل_ريدوندانسي_ريموفينج_يفيدينتيال_نيورال_نيتورك": "torchood.model.RedundancyRemovingEvidentialNeuralNetwork",
    "تورتشود_موديل_يفيدينك_ريكونسيليد_نيورال_نيتورك": "torchood.model.EvidenceReconciledNeuralNetwork",
    "تورتشود_موديل_يفيدينك_ريكونسيليد_نيورال_نيتورك_فوروارد": "torchood.model.EvidenceReconciledNeuralNetwork.forward",
    "تورتشود_موديل_يفيدينك_نيورال_نيتورك": "torchood.model.EvidenceNeuralNetwork",
    "تورتشود_موديل_يفيدينك_نيورال_نيتورك_بريديكت": "torchood.model.EvidenceNeuralNetwork.predict",
    "تورتشود_موديل_يفيدينك_نيورال_نيتورك_فوروارد": "torchood.model.EvidenceNeuralNetwork.forward",
    "تورتشود_موديل_يفيدينك_نيورال_نيتورك_كريتيريون": "torchood.model.EvidenceNeuralNetwork.criterion",
}

TORCHOOD_CONSTS = {
}

IMPORT_MODULES = ['torchood', 'torchood.model']
IMPORT_CHECK = r"(?<![\w.])(?:torchood)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TORCHOOD_HELP = [
    "# torchood - مكتبة torchood للغة APL",
]

_TORCHOOD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _torchood_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TORCHOOD_CONSTS:
        return TORCHOOD_CONSTS[word]
    if word in TORCHOOD_FUNCS:
        return TORCHOOD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TORCHOOD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TORCHOOD_TOKEN.sub(_torchood_replace, text)
