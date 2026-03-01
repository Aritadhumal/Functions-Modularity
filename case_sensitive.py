def count_vowels(text, case_sensitive=False):
    count = 0
    vowels_lower = "aeiou"
    vowels_all = "aeiouAEIOU"
    
    for char in text:
        if case_sensitive:
            if char in vowels_lower:
                count += 1
        else:
            if char in vowels_all:
                count += 1
    
    return count



text1 = "Hello World"
text2 = "Education is Important"
text3 = "PYTHON Programming"


for text in [text1, text2, text3]:
    print(f"Text: '{text}' - Vowels (case_sensitive=False):", count_vowels(text))
    print(f"Text: '{text}' - Vowels (case_sensitive=True):", count_vowels(text, True))
    print()