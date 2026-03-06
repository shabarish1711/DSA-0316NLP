import random

text = "the cat sat on the mat"
words = text.split()

# Build bigram dictionary
bigrams = {words[i]: words[i+1:] for i in range(len(words)-1)}

# Generate text
word = random.choice(words)
output = [word]
for _ in range(5):
    if word in bigrams:
        word = random.choice(bigrams[word])
        output.append(word)

print(" ".join(output))