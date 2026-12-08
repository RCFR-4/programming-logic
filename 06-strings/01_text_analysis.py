# Read a text without accented characters and display the number of characters, words, vowels, consonants and digits. Ignore differences between uppercase and lowercase letters when classifying characters.

text = input("Enter a text: ")

character_count = len(text)
word_count = len(text.split())
vowel_count = 0
digit_count = 0
consonant_count = 0

for character in text:
    if character.lower() in "aeiou":
        vowel_count += 1
    elif character.isdigit():
        digit_count += 1
    elif character.isalpha():
        consonant_count += 1

print(f"\nNumber of characters: {character_count}")
print(f"Number of words: {word_count}")
print(f"Number of vowels: {vowel_count}")
print(f"Number of consonants: {consonant_count}")
print(f"Number of digits: {digit_count}\n")