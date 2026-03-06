import nltk

grammar = nltk.PCFG.fromstring("""
S -> NP VP [1.0]
NP -> 'dog' [0.5] | 'dogs' [0.5]
VP -> 'runs' [1.0]
""")

parser = nltk.ViterbiParser(grammar)
print(list(parser.parse("dog runs".split())))