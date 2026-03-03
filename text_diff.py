import difflib

text1 = input("Enter first text:\n")
text2 = input("\nEnter second text:\n")

words1 = text1.split()
words2 = text2.split()

diff = difflib.ndiff(words1, words2)

print("\nDifferences:")
for word in diff:
    if word.startswith("- "):
        print(f"Removed: {word[2:]}")
    elif word.startswith("+ "):
        print(f"Added: {word[2:]}")
