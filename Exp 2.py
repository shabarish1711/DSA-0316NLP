def fsa_ab(s):
    return s.endswith("ab")

print(fsa_ab("cab"))    
print(fsa_ab("aab"))    
print(fsa_ab("abc"))    
print(fsa_ab("abab"))   
