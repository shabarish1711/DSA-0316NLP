import re

def parse_fopc(expr):
    # Tokenize using regex
    tokens = re.findall(r'[A-Za-z]+|\(|\)|->|forall|exists', expr)
    
    # Very simple structure: just show tokens
    return tokens

# Example logical expression
expression = "(forall x (dog(x) -> animal(x)))"

parsed = parse_fopc(expression)
print("Original Expression:", expression)
print("Parsed Tokens:", parsed)