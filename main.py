#Input paragraph
text = input("Enter a paragraph:\n")
#Split into sentences
sentences = text.split(".")
#Create word frequency dictionary
word_freq = {}
for word in text.lower().split():
    if word not in word_freq:
        word_freq[word] = 1
    else:
        word_freq[word] += 1
#Score each sentence
scores = {}
for sentence in sentences:
    score = 0
    for word in sentence.lower().split():
        if word in word_freq:
            score += word_freq[word]
    scores[sentence] = score
#Get top 3 sentences
top_sentences = sorted(scores, key=scores.get, reverse=True)[:3]
#Print summary
print("\nSummary:")
for s in top_sentences:
    if s.strip() != "":
        print("-", s.strip())

