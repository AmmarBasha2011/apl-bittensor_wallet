"""مولّد تلقائياً — مكتبة bittensor_wallet لـ APL.

مكتبة bittensor_wallet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bittensor_wallet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITTENSOR_WALLET_FUNCS = {
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل": "bittensor_wallet.mock.keyfile_mock.MockKeyfile",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_جلب_كيبير": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.get_keypair",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_ديكريبت": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.decrypt",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_ضبط_كيبير": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.set_keypair",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_ماك_ديرس": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.make_dirs",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_هل_ريدابل": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.is_readable",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_هل_وريتابل": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.is_writable",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_هل_ينكريبتيد": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.is_encrypted",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_يكسيستس_عند_ديفيك": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.exists_on_device",
    "بيتينسور_واليت_موك_كيفيل_موك_موك_كيفيل_ينكريبت": "bittensor_wallet.mock.keyfile_mock.MockKeyfile.encrypt",
    "بيتينسور_واليت_موك_واليت_موك_جلب_موك_كولدكي": "bittensor_wallet.mock.wallet_mock.get_mock_coldkey",
    "بيتينسور_واليت_موك_واليت_موك_جلب_موك_كيبير": "bittensor_wallet.mock.wallet_mock.get_mock_keypair",
    "بيتينسور_واليت_موك_واليت_موك_جلب_موك_هوتكي": "bittensor_wallet.mock.wallet_mock.get_mock_hotkey",
    "بيتينسور_واليت_موك_واليت_موك_جلب_موك_واليت": "bittensor_wallet.mock.wallet_mock.get_mock_wallet",
    "بيتينسور_واليت_موك_واليت_موك_موك_واليت": "bittensor_wallet.mock.wallet_mock.MockWallet",
}

BITTENSOR_WALLET_CONSTS = {
    "بيتينسور_واليت_بيتينسور_واليت_كريبتو_سر2519": "bittensor_wallet.bittensor_wallet.CRYPTO_SR25519",
    "بيتينسور_واليت_بيتينسور_واليت_كريبتو_يد2519": "bittensor_wallet.bittensor_wallet.CRYPTO_ED25519",
    "بيتينسور_واليت_كريبتو_سر2519": "bittensor_wallet.CRYPTO_SR25519",
    "بيتينسور_واليت_كريبتو_يد2519": "bittensor_wallet.CRYPTO_ED25519",
    "بيتينسور_واليت_كيبير_كريبتو_سر2519": "bittensor_wallet.keypair.CRYPTO_SR25519",
    "بيتينسور_واليت_كيبير_كريبتو_يد2519": "bittensor_wallet.keypair.CRYPTO_ED25519",
    "بيتينسور_واليت_وتيلس_SS58_فورمات": "bittensor_wallet.utils.SS58_FORMAT",
}

IMPORT_MODULES = ['bittensor_wallet', 'bittensor_wallet.bittensor_wallet', 'bittensor_wallet.keypair', 'bittensor_wallet.mock.keyfile_mock', 'bittensor_wallet.mock.wallet_mock', 'bittensor_wallet.utils']
IMPORT_CHECK = r"(?<![\w.])(?:bittensor_wallet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITTENSOR_WALLET_HELP = [
    "# bittensor_wallet - مكتبة bittensor_wallet للغة APL",
]

_BITTENSOR_WALLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bittensor_wallet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITTENSOR_WALLET_CONSTS:
        return BITTENSOR_WALLET_CONSTS[word]
    if word in BITTENSOR_WALLET_FUNCS:
        return BITTENSOR_WALLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITTENSOR_WALLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITTENSOR_WALLET_TOKEN.sub(_bittensor_wallet_replace, text)
