text = "John said he will come tomorrow."

# Naive resolution: replace pronoun 'he' with antecedent 'John'
resolved = text.replace("he", "John")

print("Original:", text)
print("Resolved:", resolved)