utterances = ["Hello!", "Can you help me?", "Thanks, goodbye!"]
labels = ["Greeting", "Question", "Closing"]

print("Dialog Acts:")
for u, l in zip(utterances, labels):
    print(f"{u} -> {l}")