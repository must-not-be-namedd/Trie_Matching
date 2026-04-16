import functools

class TrieNode:
    def __init__(self, key=""):
        self.key = key
        self.children = {}
        self.action = None
        self.depth = 0

class RuleTrie:
    def __init__(self):
        self.root = TrieNode(key="Root")
        self.rule_count = 0
        self.allow_count = 0
        self.block_count = 0

    def insert(self, prefix: str, action: str):
        node = self.root
        for i, char in enumerate(prefix):
            if char not in node.children:
                node.children[char] = TrieNode(key=char)
            node = node.children[char]
            node.depth = i + 1
        
        # If updating existing rule or creating new
        if node.action is None:
            self.rule_count += 1
            if action == "ALLOW":
                self.allow_count += 1
            elif action == "BLOCK":
                self.block_count += 1
        else:
            # Adjust counts if modifying
            if node.action == "ALLOW" and action == "BLOCK":
                self.allow_count -= 1
                self.block_count += 1
            elif node.action == "BLOCK" and action == "ALLOW":
                self.block_count -= 1
                self.allow_count += 1
                
        node.action = action

    def delete(self, prefix: str):
        # Simplistic deletion: clear the action.
        # In a strict implementation, we would prune unused branches.
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
            
        if node.action is not None:
            if node.action == "ALLOW":
                self.allow_count -= 1
            else:
                self.block_count -= 1
            node.action = None
            self.rule_count -= 1
            return True
        return False

    @functools.lru_cache(maxsize=2048)
    def match(self, ip: str):
        """
        Navigates the Trie, capturing the longest prefix match.
        Returns: (matched_prefix, action, path_traversed)
        """
        node = self.root
        best_match = ""
        best_action = "DEFAULT_DENY" # Default policy if no match found
        path = ["Root"]
        current_str = ""

        # Check Root for catch-all rule
        if node.action is not None:
             best_match = "Catch-All"
             best_action = node.action

        for char in ip:
            if char in node.children:
                node = node.children[char]
                current_str += char
                path.append(char)
                if node.action is not None:
                    best_match = current_str
                    best_action = node.action
            else:
                break
        
        return best_match, best_action, path

    def get_all_rules(self):
        """Recursively fetches all rules for display."""
        rules = []
        def dfs(node, current_prefix):
            if node.action is not None:
                rules.append({"Prefix": current_prefix, "Action": node.action, "Length": len(current_prefix)})
            for char, child in node.children.items():
                dfs(child, current_prefix + char)
        dfs(self.root, "")
        return sorted(rules, key=lambda x: x["Length"], reverse=True)
