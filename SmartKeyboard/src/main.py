from trie import Trie
from dictionary import DictionaryLoader

trie = Trie()

loader = DictionaryLoader(trie)

count = loader.load("../data/dictionary.txt")

print("Words Loaded:", count)

print()

print(trie.autocomplete("he"))

print(trie.autocomplete("do"))

print(trie.autocomplete("gr"))