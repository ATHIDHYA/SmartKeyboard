from trie import Trie
from dictionary import DictionaryLoader

trie = Trie()

loader = DictionaryLoader(trie)
loader.load("../data/dictionary.txt")

print("Smart Keyboard")
print("----------------------")

while True:

    text = input("Type: ").lower()

    if text == "exit":
        break

    suggestions = trie.autocomplete(text)

    print()

    print("Suggestions:")

    for word in suggestions:
        print(" >", word)

    print()