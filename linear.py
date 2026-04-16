class LinearRuleEngine:
    def __init__(self):
        self.rules = {}  # prefix -> action

    def insert(self, prefix: str, action: str):
        self.rules[prefix] = action

    def delete(self, prefix: str):
        if prefix in self.rules:
            del self.rules[prefix]

    def match(self, ip: str):
        best_prefix = ""
        best_action = "DEFAULT_DENY"
        
        for prefix, action in self.rules.items():
            if ip.startswith(prefix):
                if len(prefix) > len(best_prefix):
                    best_prefix = prefix
                    best_action = action
                    
        return best_prefix if best_prefix else "", best_action
