def pluralize(noun):
    # Rule 1: nouns ending with s, sh, ch, x, z → add "es"
    if noun.endswith(("s", "sh", "ch", "x", "z")):
        return noun + "es"
    
    # Rule 2: nouns ending with consonant + y → replace y with "ies"
    elif noun.endswith("y") and len(noun) > 1 and noun[-2].lower() not in "aeiou":
        return noun[:-1] + "ies"
    
    # Rule 3: default → just add "s"
    else:
        return noun + "s"

# Test cases
words = ["cat", "bus", "baby", "box", "dog"]
for w in words:
    print(f"{w} → {pluralize(w)}")