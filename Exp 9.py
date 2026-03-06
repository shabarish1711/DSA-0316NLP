import nltk
from nltk.tag import RegexpTagger

patterns = [
    (r'.*ing$', 'VBG'),   # gerunds
    (r'.*s$', 'NNS'),     # plural nouns
    (r'.*', 'NN')         # default noun
]

tagger = RegexpTagger(patterns)
print("Rule-based Tags:", tagger.tag("dogs are running".split()))