import random
import networkx as nx
import matplotlib.pyplot as plt

def generate_random_ip():
    """Generates a random IPv4 address string."""
    return f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"

def hierarchy_pos(G, root=None, width=1., vert_gap=0.2, vert_loc=0, xcenter=0.5):
    """
    Creates a hierarchical tree layout for NetworkX graph.
    """
    if not nx.is_tree(G):
        raise TypeError('cannot use hierarchy_pos on a graph that is not a tree')

    if root is None:
        if isinstance(G, nx.DiGraph):
            root = next(iter(nx.topological_sort(G)))
        else:
            root = random.choice(list(G.nodes))

    def _hierarchy_pos(G, node, width=1., vert_gap=0.2, vert_loc=0, xcenter=0.5, pos=None, parent=None):
        if pos is None:
            pos = {node: (xcenter, vert_loc)}
        else:
            pos[node] = (xcenter, vert_loc)
        children = list(G.neighbors(node))
        if not isinstance(G, nx.DiGraph) and parent is not None:
            children.remove(parent)  
        if len(children) != 0:
            dx = width / len(children) 
            nextx = xcenter - width/2 - dx/2
            for child in children:
                nextx += dx
                pos = _hierarchy_pos(G, child, width=dx, vert_gap=vert_gap, 
                                    vert_loc=vert_loc-vert_gap, xcenter=nextx,
                                    pos=pos, parent=node)
        return pos

    return _hierarchy_pos(G, root, width, vert_gap, vert_loc, xcenter)

def build_networkx_graph(trie_root):
    G = nx.DiGraph()
    def traverse(node, parent_id, current_path):
        node_id = current_path if current_path else "Root"
        label = node.key if node.key else "RT"
        G.add_node(node_id, label=label, action=node.action)
        
        if parent_id is not None:
            G.add_edge(parent_id, node_id)
            
        for char, child_node in node.children.items():
            child_path = f"{current_path}{char}"
            traverse(child_node, node_id, child_path)

    traverse(trie_root, None, "")
    return G

def plot_trie_matplotlib(G, highlighted_path=None):
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor('#0b0e1400') # Transparent background
    ax.set_facecolor('#0b0e1400')
    
    try:
        if "Root" in G:
            pos = hierarchy_pos(G, root="Root")
        else:
            pos = nx.spring_layout(G)
    except Exception:
        pos = nx.spring_layout(G)
        
    labels = nx.get_node_attributes(G, 'label')
    actions = nx.get_node_attributes(G, 'action')
    
    node_colors = []
    for node in G.nodes():
        act = actions.get(node)
        if act == "ALLOW":
            node_colors.append('#2ecc71')
        elif act == "BLOCK":
            node_colors.append('#e74c3c')
        else:
            node_colors.append('#2d333f80') # Hex with alpha (0.5)

    edge_colors = ['#4a556866'] * len(G.edges()) # Hex with alpha (0.4)
    edge_widths = [1.0] * len(G.edges())
    
    if highlighted_path and len(highlighted_path) > 1:
        path_ids = ["Root"]
        curr = ""
        for char in highlighted_path[1:]:
            curr += char
            path_ids.append(curr)
            
        highlighted_edges = list(zip(path_ids[:-1], path_ids[1:]))
        for i, edge in enumerate(list(G.edges())):
            if edge in highlighted_edges:
                edge_colors[i] = '#00d2ff'
                edge_widths[i] = 3.0
                
    nx.draw(G, pos, ax=ax, labels=labels, 
            node_color=node_colors, 
            font_size=10, font_weight='bold', font_color='white',
            node_size=700, edge_color=edge_colors, width=edge_widths,
            arrows=True, arrowsize=15)
            
    return fig

def get_latency_html(latency_ms):
    if latency_ms < 0.05:
        return f"<span style='color:#2ecc71'>⚡ ULTRA FAST ({latency_ms:.3f} ms)</span>"
    elif latency_ms < 0.2:
        return f"<span style='color:#f1c40f'>⏱ OPTIMAL ({latency_ms:.3f} ms)</span>"
    else:
        return f"<span style='color:#e74c3c'>🐢 LATENCY SPIKE ({latency_ms:.3f} ms)</span>"

def get_fun_facts():
    return [
        "Tries are also known as digital trees because they are used to store data that can be represented as a sequence of digits or characters.",
        "The term 'Trie' was coined by René de la Briandais in 1959, later refined by Edward Fredkin.",
        "Modern core routers use high-speed implementations of Tries (like Radix Trees or PATRICIA Tries) to handle millions of packets per second.",
        "A Trie allows for O(L) lookup complexity where L is the length of the string, making it independent of the number of entries (N) in the database!",
        "Tries are the backbone of features like Auto-complete, Spell-checkers, and IP Address Routing.",
        "Space optimization in Tries can be achieved using 'Compressed Tries' where nodes with only one child are merged."
    ]

def get_myths():
    return [
        ("Myth: Linear search is 'fast enough' for security rules.", "Reality: With 10,000+ rules, searching linearly can introduce milliseconds of delay per packet, crippling high-speed networks."),
        ("Myth: Tries consume massive amounts of memory.", "Reality: While they can use more memory than a flat list, prefix matching allows Tries to share common nodes, often saving space in large datasets."),
        ("Myth: Hash maps are better than Tries for everything.", "Reality: Hash maps are great for exact matches, but they cannot do 'Longest Prefix Match' which is essential for routing."),
    ]

def get_smart_suggestion(trie, partial_ip):
    """Suggests the closest matching prefix in the Trie for a given input."""
    if not partial_ip:
        return None
    
    node = trie.root
    current_match = ""
    for char in partial_ip:
        if char in node.children:
            node = node.children[char]
            current_match += char
        else:
            break
            
    # If the current node has an action, it's a suggestion
    if node.action:
        return {"prefix": current_match, "action": node.action}
    
    # Otherwise, look at children to find a common descendant
    def find_first_descendant(n, p):
        if n.action:
            return {"prefix": p, "action": n.action}
        for char, child in n.children.items():
            res = find_first_descendant(child, p + char)
            if res: return res
        return None
    
    return find_first_descendant(node, current_match)
