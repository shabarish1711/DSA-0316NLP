import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger_eng')

text = "The cat sat on the mat"
tokens = word_tokenize(text)
tags = nltk.pos_tag(tokens)
print("POS Tags:", tags)