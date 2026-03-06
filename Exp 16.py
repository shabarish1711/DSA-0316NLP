import spacy

nlp = spacy.load("en_core_web_sm")


text = "Barack Obama was born in Hawaii and served as President of the USA."
doc = nlp(text)

print("Named Entities:")
for ent in doc.ents:
    print(ent.text, "->", ent.label_)