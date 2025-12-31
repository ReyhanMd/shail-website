import re

file_path = "/Users/reyhan/SHAIL WEBSITE LAUNCH DESIGN /USER SHAIL INTERACTION/page.html"

with open(file_path, "r", errors="ignore") as f:
    content = f.read()

matches = [m.start() for m in re.finditer(r"Hanzo", content, re.IGNORECASE)]

print(f"Found {len(matches)} matches.")

for i, start_index in enumerate(matches):
    # Print context around the match
    snippet = content[max(0, start_index - 100):min(len(content), start_index + 100)]
    print(f"Match {i+1} at index {start_index}:")
    print(f"...{snippet}...")
    print("-" * 20)
