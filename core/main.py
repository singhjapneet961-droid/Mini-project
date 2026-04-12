import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from data.data_loader import file_loader, save_processed_data, save_summary
from preprocessing import data_preprocesser, stopword_remover
from configs.configs import STOPWORDS


# Load data instead of hardcoding
text = file_loader()

# Preprocess (tokens)
tokens = data_preprocesser(text)
tokens = stopword_remover(tokens)

# Save processed data
save_processed_data(tokens)

# Split into sentences
sentences = text.split(".")

# Create word frequency dictionary
word_freq = {}
for word in text.lower().split():
    if word not in word_freq:
        word_freq[word] = 1
    else:
        word_freq[word] += 1

# Score each sentence
scores = {}
for sentence in sentences:
    score = 0
    for word in sentence.lower().split():
        if word in word_freq:
            score += word_freq[word]
    scores[sentence] = score

# Get top 3 sentences
top_sentences = sorted(scores, key=scores.get, reverse=True)[:3]


print("\nSummary:")
clean_summary = []

for s in top_sentences:
    if s.strip() != "":
        print("-", s.strip())
        clean_summary.append(s.strip())

# Save summary to file
save_summary(clean_summary)
