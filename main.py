import re
from collections import Counter
import string

def analyze_text(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        return "Error: File not found."

    # 1. Word count
    # We define a word as a sequence of alphanumeric characters (including hyphens for words like "end-to-end")
    # Improved regex to handle contractions like "don't" and "it's"
    words = re.findall(r"\b[\w'-]+\b", text.lower())
    word_count = len(words)

    # 2. Sentence count
    # Sentences usually end with ., !, or ?
    sentences = re.split(r'[.!?]+', text)
    # Filter out empty strings from the split
    sentences = [s.strip() for s in sentences if s.strip()]
    sentence_count = len(sentences)

    # 3. Top 10 most frequent words (ignoring punctuation)
    # We already have the 'words' list which is lowercased and punctuation-free (mostly)
    # Let's ensure we remove any standalone punctuation if any slipped through
    clean_words = [w for w in words if any(c.isalnum() for c in w)]
    word_freq = Counter(clean_words)
    top_10_words = word_freq.most_common(10)

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "top_10_words": top_10_words
    }

if __name__ == "__main__":
    results = analyze_text('sample_text.txt')
    if isinstance(results, dict):
        print(f"--- Text Analysis Results ---")
        print(f"Total Word Count: {results['word_count']}")
        print(f"Total Sentence Count: {results['sentence_count']}")
        print(f"Top 10 Most Frequent Words:")
        for word, freq in results['top_10_words']:
            print(f"  - {word}: {freq}")
    else:
        print(results)
