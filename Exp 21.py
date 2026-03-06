import spacy

# Load SpaCy English model
nlp = spacy.load("en_core_web_sm")

# Input sentence
doc = nlp("The big dog chased the small cat in the garden.")

# Extract noun phrases
print("Noun Phrases found:")
for chunk in doc.noun_chunks:
    print("-", chunk.text)