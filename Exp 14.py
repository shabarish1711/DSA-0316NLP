import nltk

grammar = nltk.CFG.fromstring("""
S -> NP_sg VP_sg | NP_pl VP_pl
NP_sg -> 'dog'
NP_pl -> 'dogs'
VP_sg -> 'runs'
VP_pl -> 'run'
""")

parser = nltk.ChartParser(grammar)
print(list(parser.parse("dogs run".split())))