from sys import prefix

from node import TrieNode


class Trie:
    def __init__(self):
        # Root node (does not store any character)
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for char in word:
            # Create a new node if character is not present
            if char not in current.children:
                current.children[char] = TrieNode()

            # Move to the next node
            current = current.children[char]

        # Mark the end of the word
        current.is_end = True

        # Increase frequency
        current.frequency += 1

    def search(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                return False

            current = current.children[char]

        return current.is_end

    def starts_with(self, prefix):
        current = self.root

        for char in prefix:
            if char not in current.children:
                return False

            current = current.children[char]

        return True

    def _collect_words(self, node, current_word, words):
        # If current node completes a word
        if node.is_end:
            words.append((current_word, node.frequency))

        # Visit every child
        for char, child in node.children.items():
            self._collect_words(child, current_word + char, words)

    def autocomplete(self, prefix, limit=5):
        current = self.root

        # Traverse to the prefix node
        for char in prefix:
            if char not in current.children:
                return []

            current = current.children[char]

        words = []

        # Collect all matching words
        self._collect_words(current, prefix, words)

        # Sort by frequency (highest first)
        words.sort(key=lambda item: item[1], reverse=True)

        # Return only the top "limit" words
        return [word for word, freq in words[:limit]]

    def increase_frequency(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                return

            current = current.children[char]

        if current.is_end:
            current.frequency += 1