from trie import Trie


class DictionaryLoader:
    def __init__(self, trie):
        self.trie = trie

    def load(self, filename):
        count = 0

        with open(filename, "r", encoding="utf-8") as file:

            for line in file:

                word = line.strip().lower()

                # Ignore blank lines
                if word == "":
                    continue

                self.trie.insert(word)
                count += 1

        return count