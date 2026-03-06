tags = [("dogs", "NN"), ("run", "NN")]

# Simple transformation rule: if word is "run", tag as verb
transformed = [(w, "VB") if w == "run" else (w, t) for w, t in tags]
print("Transformed Tags:", transformed)