import sys
import re

file_path = "/Users/reyhan/SHAIL WEBSITE LAUNCH DESIGN /Home page of shail/page.html"

with open(file_path, "r") as f:
    content = f.read()

# 1. Mike Bennet Replacement (Broad search)
# Search case-insensitive "Bennet" to identify typos like "Benedit"
content = re.sub(r'Mike\s*Bennet+s?', 'Reyhan', content, flags=re.IGNORECASE)
content = re.sub(r'Mike\s*Benedit', 'Reyhan', content, flags=re.IGNORECASE) # Catch the typo seen in index.html

# 2. Fix "By REYHAN" Link (Multiline)
# Matches <a ... href="./about-me/page.html" ...>TEXT</a>
# [\s\S] matches any character including newline
regex_link = r'<a\b[\s\S]*?href=["\']\./about-me/page\.html["\'][\s\S]*?>([\s\S]*?)</a>'
content = re.sub(regex_link, r'\1', content, flags=re.IGNORECASE)

# 3. Clean up after Main
# Find </main>
# Find start of scripts (usually <script or <div id="overlay"> if valid but scripts come later)
# The view showed:
# </main>
# <div class="framer-1kl5wz7-container"> ... 
# ...
# <script data-cfasync="false" ...
# We want to remove the divs between main and script.
# Let's find </main> and the FIRST <script that follows.
main_close_re = re.compile(r'</main\s*>', re.IGNORECASE)
match_main = main_close_re.search(content)

if match_main:
    end_main_pos = match_main.end()
    
    # Find next script tag
    script_re = re.compile(r'<script\b', re.IGNORECASE)
    match_script = script_re.search(content, end_main_pos)
    
    if match_script:
        start_script = match_script.start()
        # Remove everything between end_main_pos and start_script
        print(f"Removing content between </main> and <script>: {start_script - end_main_pos} chars")
        content = content[:end_main_pos] + "\n" + content[start_script:]
    else:
        print("Could not find script tag after main")
else:
    print("Could not find </main>")

# 4. Remove any remaining "hidden-1o9ywng" style blocks if they are floating?
# (Optional/Risky) - Sticking to structured removal.

# 5. Update index.html to point to this page
# We will just write a new index.html content here or separately.
# The user asked to delete other pages.
# I'll handle index.html separately or here?
# Let's just focus on page.html here.

with open(file_path, "w") as f:
    f.write(content)
print("page.html updated.")
