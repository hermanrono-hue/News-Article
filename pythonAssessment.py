import re

def identify_most_common_word(text):
    if not text.strip():
        return None

    pattern = r"\b\w+\b"
    words = re.findall(pattern, text.lower())

    if not words:
        return None

    word_frequency = {}
    for word in words:
        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1

    most_common_word = None
    max_count = 0
    word_items = list(word_frequency.items())
    i = 0
    while i < len(word_items):
        word, count = word_items[i]
        if count > max_count:
            max_count = count
            most_common_word = word
        i += 1

    return most_common_word

def count_specific_word(text, word):
    if not text:
        return 0

    if word not in text:
        return 0

    pattern = rf"\b{word}\b"
    match = re.findall(pattern, text, flags=re.IGNORECASE)
    return len(match)


def count_paragraphs(text):
    if not text.strip():
        return 1

    pattern = r"\n\s*\n"
    segments = re.split(pattern, text)
    paragraphs = []
    for paragraph in segments:
        if paragraph.strip():
            paragraphs.append(paragraph)
    return len(paragraphs)


def calculate_average_word_length(text):
    if not text.strip():
        return 0.00

    pattern = r"\b\w+\b"
    words = re.findall(pattern, text)

    if not words:
        return 0.00

    total_length = sum(len(word) for word in words)
    return float(total_length / len(words))



def count_sentences(text):
    if not text.strip():
        return 1

    pattern = r"[^.!?]+[.!?]"
    sentences = re.findall(pattern, text)
    if sentences:
        return len(sentences)
    else:
        return 1