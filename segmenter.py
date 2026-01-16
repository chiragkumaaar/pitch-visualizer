import nltk
from nltk.tokenize import sent_tokenize

def segment_story(text):
    """
    Splits narrative text into logical scenes using sentence tokenization.
    Returns a list of sentences (scenes).
    """
    scenes = sent_tokenize(text)
    return scenes
