import sys
import re

file_path = "/Users/reyhan/SHAIL WEBSITE LAUNCH DESIGN /Home page of shail/page.html"

try:
    with open(file_path, "r") as f:
        content = f.read()

    # 1. Mike Bennet -> Reyhan
    content = content.replace("Mike Bennet", "Reyhan")
    content = content.replace("Mike Bennett", "Reyhan") # Just in case

    # 2. Remove Link "By REYHAN"
    # Pattern: <a ... href="./about-me/page.html" ...>By REYHAN</a>
    # We want to replace <a ...>(By REYHAN)</a> with By REYHAN
    # Note: The href might vary slightly or attributes order.
    # We target the specific href.
    content = re.sub(r'<a [^>]*href=["\']\./about-me/page\.html["\'][^>]*>(.*?)</a>', r'\1', content, flags=re.IGNORECASE)

    # 3. Truncate Content
    def find_closing_tag(html_content, start_pos, tag_name):
        # find matching closing tag matching nesting
        count = 0
        tag_open_re = re.compile(r'<' + tag_name + r'\b[^>]*>', re.IGNORECASE)
        tag_close_re = re.compile(r'</' + tag_name + r'\s*>', re.IGNORECASE)
        
        # Combine regex for scanning
        token_re = re.compile(r'(<' + tag_name + r'\b[^>]*>|</' + tag_name + r'\s*>)', re.IGNORECASE)
        
        for match in token_re.finditer(html_content, start_pos):
            if match.group(1).lower().startswith('<' + tag_name):
                count += 1
            else:
                count -= 1
            
            if count == 0:
                print(f"Found closing {tag_name} at {match.end()}")
                return match.end(), match.start() # end_index (after >), start_index (before <)
                
        return -1, -1

    # Find Content top
    start_pattern_re = re.compile(r'<div [^>]*data-framer-name="Content top"[^>]*>')
    match_top = start_pattern_re.search(content)

    if match_top:
        print("Found Content Top")
        start_pos = match_top.start()
        end_pos_top, _ = find_closing_tag(content, start_pos, "div")
        
        if end_pos_top != -1:
            # Find Main
            main_marker_re = re.compile(r'<main [^>]*data-framer-name="Main"[^>]*>')
            match_main = main_marker_re.search(content)
            
            if match_main:
                print("Found Main")
                # Find Main closing
                end_pos_main, start_close_main = find_closing_tag(content, match_main.start(), "main")
                
                if start_close_main != -1:
                    # Remove content between Content Top End and Main Close Start
                    # This keeps </main> but removes siblings of Content Top
                    print(f"Removing content from {end_pos_top} to {start_close_main}")
                    content = content[:end_pos_top] + content[start_close_main:]
                else:
                    print("Could not find closing Main tag")
            else:
                print("Could not find Main tag")
        else:
            print("Could not find Content top closing div")
    else:
        print("Could not find Content top div")

    # 4. Remove Footers (after Main, assuming they are siblings or close)
    # Remove any footer tags
    content = re.sub(r'<footer\b[^>]*>.*?</footer>', '', content, flags=re.DOTALL)

    # 5. Save
    with open(file_path, "w") as f:
        f.write(content)
    print("File updated successfully.")

except Exception as e:
    print(f"Error: {e}")
