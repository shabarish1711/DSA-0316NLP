import nltk

grammar = nltk.CFG.fromstring("""
S -> NP VP
NP -> 'dog'
VP -> 'runs'
""")

parser = nltk.ChartParser(grammar)
for tree in parser.parse("dog runs".split()):
    print(tree)