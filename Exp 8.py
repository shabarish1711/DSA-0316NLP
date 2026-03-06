import random

words = ["dog", "runs", "fast"]
possible_tags = ["NOUN", "VERB", "ADV"]

# Assign random tags
tagged = [(w, random.choice(possible_tags)) for w in words]
print("Stochastic Tags:", tagged)