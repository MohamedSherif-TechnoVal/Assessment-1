def word_frequency(text):
    text = text.lower()
    words = text.split()
    frequency = {}
    
    for word in words:
        clean_word = ""
        for char in word:
            if char.isalpha():
                clean_word += char
        
        if clean_word == "":
            continue
            
        if clean_word in frequency:
            frequency[clean_word] += 1
        else:
            frequency[clean_word] = 1
    
    return frequency

text = "the cat sat on the mat the cat"
print(word_frequency(text))