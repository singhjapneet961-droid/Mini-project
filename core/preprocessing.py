import re
from configs.configs import STOPWORDS


def data_preprocesser(data):
    s = data.lower()

    # Remove punctuation
    clean_text = re.sub(r"[^\w\s]", "", s)
    # [] → character set
    # ^ → NOT
    # \w → letters + numbers
    # \s → whitespace
    # → removes everything except letters, numbers, spaces

    # Remove extra spaces
    clean_text = " ".join(clean_text.split())

    # Tokenize
    tokens = clean_text.split()

    return tokens


def stopword_remover(tokens):
    filtered_tokens = []

    for word in tokens:
        if word not in STOPWORDS:
            filtered_tokens.append(word)

    return filtered_tokens

