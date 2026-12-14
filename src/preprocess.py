
import re

_URL  = re.compile(r"https?://\S+|www\.\S+")
_MENT = re.compile(r"[@#]\w+")
_NUM  = re.compile(r"\d+")
_PUNC = re.compile(r"[^a-z\s]")
_SPC  = re.compile(r"\s+")

_stemmer = None
_stopwords = None

def _lazy_sastrawi(use_stem, use_stop):
    global _stemmer, _stopwords
    if use_stem and _stemmer is None:
        from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
        _stemmer = StemmerFactory().create_stemmer()
    if use_stop and _stopwords is None:
        from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
        _stopwords = set(StopWordRemoverFactory().get_stop_words())

def preprocess(text, use_stem=False, use_stop=False):
    text = str(text).lower()
    text = _URL.sub(" ", text)
    text = _MENT.sub(" ", text)
    text = _NUM.sub(" ", text)
    text = _PUNC.sub(" ", text)
    text = _SPC.sub(" ", text).strip()
    if use_stem or use_stop:
        _lazy_sastrawi(use_stem, use_stop)
        words = text.split()
        if use_stop:
            words = [w for w in words if w not in _stopwords]
        text = " ".join(words)
        if use_stem:
            text = _stemmer.stem(text)
    return text
