def are_anagrams(s1, s2):
    if len(s1) != len(s2):
        return False
    
    count = {}
    
    for letter in s1:
        if letter in count:
            count[letter] += 1
        else:
            count[letter] = 1
    
    for letter in s2:
        if letter not in count:
            return False
        count[letter] -= 1
    
    for key in count:
        if count[key] != 0:
            return False
    
    return True

print(are_anagrams("listen", "silent"))
print(are_anagrams("hello", "world"))