# Read a word or phrase without accented characters and normalize it by retaining only lowercase letters. Reject texts without letters, display the normalized and reversed texts and determine whether the text is a palindrome.

text = input("Enter a word or phrase: ")

normalized = ""

for character in text:
    if character.isalpha():
        normalized += character.lower()

if len(normalized) == 0:
    print("Invalid text")
else:
    print(f"Normalized text: {normalized}")

    reversed_text = normalized[::-1]

    print(f"Reversed text: {reversed_text}")

    if reversed_text == normalized:
        print("\nThe text is a palindrome\n")
    else:
        print("\nThe text is not a palindrome\n")