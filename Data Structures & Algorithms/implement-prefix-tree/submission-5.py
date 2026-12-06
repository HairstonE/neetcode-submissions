class Node:
    def __init__(self, letter):
        self.letter = letter
        self.next = {}
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = Node("")
        

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.next:
                node.next.update({c: Node(c)})
                node = node.next[c]
            else:   
                node = node.next[c]
        node.end = True

    def search(self, word: str) -> bool:
        node = self.root
        for i, c in enumerate(word):
            if c in node.next:
                node = node.next[c]
            else:
                return False
        return node.end
        

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for i, c in enumerate(prefix):
            if c in node.next:
                node = node.next[c]
            else:
                return False
        return True
        
        