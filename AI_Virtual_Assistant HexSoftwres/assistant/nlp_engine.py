import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt")

def process_text(text):
    tokens = word_tokenize(text)
    return tokens