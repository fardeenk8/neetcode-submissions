class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False
    
    def insert(self, word: str) -> None:
        node = self

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
                
            node = node.children[char]

        node.is_word = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for word in words:
            root.insert(word)

        rows, cols = len(board), len(board[0])
        res, visited = set(), set()

        def dfs(r,c,node, word):
            if (r<0 or c<0 or r == rows or c == cols or (r,c) in visited or board[r][c] not in node.children):
                return
            
            visited.add((r,c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.is_word:
                res.add(word)

            dfs(r+1,c,node, word)
            dfs(r-1,c,node, word)
            dfs(r,c+1,node, word)
            dfs(r,c-1,node, word)
            visited.remove((r,c))

        for r in range(rows):
            for c in range(cols):
                dfs(r,c, root, "")

        return list(res)

            
