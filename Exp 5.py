import nltk
from nltk.stem import PorterStemmer

# Initialize the stemmer
stemmer = PorterStemmer()

# List of words to stem
words = ["running", "flies", "easily", "fairly", "cats", "studies", "playing"]

# Perform stemming
for word in words:
    print(f"{word} --> {stemmer.stem(word)}")