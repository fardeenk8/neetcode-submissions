class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True
        

    def search(self, word: str) -> bool:

        def dfs(node, index):
            #Base Case
            if index == len(word):
                return node.is_end

            #Handle normal characters
            if word[index] != ".":
                char = word[index]

                if char not in node.children:
                    return False
                
                return dfs(node.children[char], index + 1)

            #Handle the wildcard '.'
            for child in node.children.values():
                if dfs(child, index + 1):
                    return True

            return False
        return dfs(self.root, 0)




        
