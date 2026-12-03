char = input("Enter a character: ").lower()

if char in ['a', 'e', 'i', 'o', 'u']:
    print(char, "is a vowel")
else:
    print(char, "is a consonant")
