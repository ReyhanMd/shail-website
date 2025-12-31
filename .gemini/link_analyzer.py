import os
import hashlib
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

ROOT_DIR = "/Users/reyhan/SHAIL WEBSITE LAUNCH DESIGN "

# Helper to hash file content
def get_file_hash(filepath):
    hasher = hashlib.md5()
    try:
        with open(filepath, 'rb') as f:
            buf = f.read()
            hasher.update(buf)
        return hasher.hexdigest()
    except Exception as e:
        return None

# HTML Parser to extract links
class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for attr, value in attrs:
                if attr == 'href':
                    self.links.append(value)

def analyze_project(root_dir):
    files_map = {} # path -> hash
    hash_map = {} # hash -> [paths]
    graph = {} # source_path -> {target: count}
    
    # 1. Scan files
    html_files = []
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.html'):
                full_path = os.path.join(root, file)
                html_files.append(full_path)
                
                # Check duplication
                file_hash = get_file_hash(full_path)
                if file_hash:
                    files_map[full_path] = file_hash
                    if file_hash not in hash_map:
                        hash_map[file_hash] = []
                    hash_map[file_hash].append(full_path)

    # 2. Parse links
    for source in html_files:
        try:
            with open(source, 'r', encoding='utf-8') as f:
                content = f.read()
            
            parser = LinkParser()
            parser.feed(content)
            
            connections = {}
            for link in parser.links:
                target = None
                
                # Clean link
                link = link.strip()
                if not link:
                    continue
                
                if link.startswith(('http://', 'https://')):
                    target = link # External
                elif link.startswith('mailto:') or link.startswith('tel:') or link.startswith('javascript:') or link.startswith('#'):
                    target = link # Special
                else:
                    # Resolve internal path relative to source file
                    # We need to simulate how browser resolves it
                    # urljoin works well for this if we treat source as base url
                    # However, local file paths can be tricky.
                    
                    # Basic resolution:
                    source_dir = os.path.dirname(source)
                    
                    # Split anchors/queries
                    link_parsed = urlparse(link)
                    link_path = link_parsed.path
                    
                    if not link_path:
                        # Just anchor or query
                         continue

                    # If absolute path (starts with /), it's usually relative to root in web server terms
                    # But here we are on file system. Assuming / refers to root of project or system?
                    # Usually in these static exports, refs are relative like ./ or ../
                    
                    if link_path.startswith('/'):
                        # Assuming relative to project root for sake of analysis, or it might be a mistake in static files
                        # Let's try to map it to project root
                        cautious_path = os.path.join(root_dir, link_path.lstrip('/'))
                        if os.path.exists(cautious_path):
                            target = cautious_path
                        else:
                            target = "MISSING_ABSOLUTE: " + link
                    else:
                        resolved_path = os.path.normpath(os.path.join(source_dir, link_path))
                        if os.path.exists(resolved_path):
                            target = resolved_path
                        else:
                            # Try adding index.html if it's a directory?
                            if os.path.exists(resolved_path) and os.path.isdir(resolved_path):
                                 target = os.path.join(resolved_path, 'index.html')
                            else:
                                target = "BROKEN_LINK: " + link

                if target:
                    # Normalize target path to be relative to project root for display
                    if target.startswith(ROOT_DIR):
                        target = target.replace(ROOT_DIR, "")
                        if target.startswith('/'): target = target[1:]
                    
                    if target not in connections:
                        connections[target] = 0
                    connections[target] += 1
            
            # Normalize source path
            rel_source = source.replace(ROOT_DIR, "")
            if rel_source.startswith('/'): rel_source = rel_source[1:]
            
            graph[rel_source] = connections

        except Exception as e:
            print(f"Error parsing {source}: {e}")

    # 3. Output Results
    print("--- DUPLICATE FILES ---")
    for h, paths in hash_map.items():
        if len(paths) > 1:
            print(f"Hash {h[:8]}:")
            for p in paths:
                print(f"  - {p.replace(ROOT_DIR, '')}")
    
    print("\n--- GRAPH DATA (MERMAID) ---")
    print("graph LR")
    
    node_ids = {}
    id_counter = 0
    
    # Assign IDs to keep graph clean
    sorted_files = sorted(graph.keys())
    for f in sorted_files:
        node_ids[f] = f"N{id_counter}"
        id_counter += 1
        # Escape characters for label
        label = f.replace('"', "'")
        print(f"    {node_ids[f]}[\"{label}\"]")

    for source, links in graph.items():
        src_id = node_ids.get(source)
        if not src_id: continue
        
        for target, count in links.items():
            # If target is a known file
            if target in node_ids:
                tgt_id = node_ids[target]
                print(f"    {src_id} -- {count} --> {tgt_id}")
            else:
                # External or broken node
                # Check if we already assigned an ID to this external target
                if target not in node_ids:
                    node_ids[target] = f"E{id_counter}"
                    id_counter += 1
                    safe_target = target.replace('"', "'")
                    # Differentiate external visually?
                    print(f"    {node_ids[target]}([\"{safe_target}\"])") # Rounded shape for external
                
                print(f"    {src_id} -- {count} --> {node_ids[target]}")
                
if __name__ == "__main__":
    analyze_project(ROOT_DIR)
