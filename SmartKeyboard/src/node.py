class TrieNode:
    def __init__(self):
        # Stores child nodes
        self.children = {}

        # True if this node represents the end of a word
        self.is_end = False

        # Number of times the word appears
        self.frequency = 0