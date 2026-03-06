from transformers import MarianMTModel, MarianTokenizer

# Load the pre-trained MarianMT model for English to French
model_name = "Helsinki-NLP/opus-mt-en-fr"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

# Ask user for input text
english_text = input("Enter English text: ")

# Tokenize the input
inputs = tokenizer(english_text, return_tensors="pt", padding=True)

# Generate translation
translated_tokens = model.generate(**inputs, max_length=100)
french_text = tokenizer.decode(translated_tokens[0], skip_special_tokens=True)

# Print the result
print("English:", english_text)
print("French Translation:", french_text)
