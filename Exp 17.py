from nltk.corpus import wordnet as wn
import nltk
nltk.download('wordnet')

# Get synsets for "dog"
synsets = wn.synsets("dog")
print("Synsets for 'dog':", synsets)

# Explore one synset
dog = wn.synset("dog.n.01")
print("Definition:", dog.definition())
print("Examples:", dog.examples())