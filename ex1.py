import re

text = "Cats: 3, Dogs: 5, Birds: 12"
pattern = r"\d+"          # regex for one or more digits
matches = re.findall(pattern, text)

print("Numbers found:", matches)
