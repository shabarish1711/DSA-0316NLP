import nltk

grammar = nltk.CFG.fromstring("""
S -> NP VP
NP -> 'dog'
VP -> 'runs'
""")

parser = nltk.parse.EarleyChartParser(grammar)
for tree in parser.parse("dog runs".split()):
    print(tree)