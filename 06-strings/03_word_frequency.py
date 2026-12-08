# Read a text without accented characters and normalize it to lowercase, treating nonletter characters as word separators. Reject texts without words and use a dictionary to store each word and its frequency. Display the individual frequencies, the total number of words and the number of distinct words.

text = input("Enter a text: ")

normalized = ""

for character in text:
    if character.isalpha():
        normalized += character.lower()
    else:
        normalized += " "

words = normalized.split()

if len(words) == 0:
    print("Invalid text")
else:
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    print("\nWord frequency:\n")

    for word, count in frequency.items():
        print(f"{word}: {count}")

    print(f"\nTotal number of words: {len(words)}")
    print(f"Number of distinct words: {len(frequency)}")