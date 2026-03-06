from nltk.wsd import lesk
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize
import nltk


nltk.download('wordnet')
nltk.download('punkt')


sentence = "I went to the bank to deposit money"
word = "bank"

# Tokenize the sentence
tokens = word_tokenize(sentence)

# Apply Lesk algorithm
sense = lesk(tokens, word)

# Display results
print("Sentence:", sentence)
print("Target Word:", word)
print("Best Sense:", sense)
print("Definition:", sense.definition())
print("Examples:", sense.examples())