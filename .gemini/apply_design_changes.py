import sys
import re

file_path = "/Users/reyhan/SHAIL WEBSITE LAUNCH DESIGN /Home page of shail/page.html"

with open(file_path, "r") as f:
    content = f.read()

# 1. Remove Download Resume Button
# Looking for the container specifically to avoid removing the wrong link.
# <div class="framer-ar218u-container"> ... <a ...> ... Download resume ... </a></div>
# Pattern: <div class="framer-ar218u-container"><a.*?Download resume.*?</a></div>
# We can use regex to find this block.
resume_btn_regex = r'<div class="framer-ar218u-container"><a[^>]*?>[\s\S]*?Download resume[\s\S]*?</a></div>'
content = re.sub(resume_btn_regex, '', content, flags=re.IGNORECASE)

# 2. Add Custom Cursor HTML and Script
cursor_html = """
<div id="custom-cursor"></div>
<style>
  #custom-cursor {
    position: fixed;
    top: 0;
    left: 0;
    width: 30px; 
    height: 30px;
    background-color: white;
    border-radius: 50%;
    pointer-events: none;
    mix-blend-mode: difference;
    z-index: 99999;
    transform: translate(-50%, -50%);
    transition: transform 0.1s ease;
  }
  body, a, button, [role="button"] {
    cursor: none !important;
  }
  
  /* Animations for SHAIL and Paragraph */
  @keyframes popUpFromDown {
    0% {
      transform: translateY(100vh) scale(0.8);
      opacity: 0;
    }
    100% {
      transform: translateY(0) scale(1);
      opacity: 1;
    }
  }

  /* Override Framer's styles if necessary or apply to specific classes */
  /* We target the specific SVG container or Text container */
  /* SHAIL H1 Container: .framer-1e3u3ha or generic h1 */
  /* Main text "SHAIL" */
  div[data-framer-name="Content top"] > div > svg {
     animation: popUpFromDown 1.5s cubic-bezier(0.16, 1, 0.3, 1) forwards !important;
     opacity: 0; /* start invisible */
     transform: translateY(100vh); /* ensure start state */
  }

  /* Paragraph Container: .framer-zya4jv */
  div[data-framer-name="Content top"] > div > div[data-framer-component-type="RichTextContainer"] {
     animation: popUpFromDown 1.5s cubic-bezier(0.16, 1, 0.3, 1) forwards !important;
     animation-delay: 0.5s;
     opacity: 0;
     transform: translateY(100vh);
  }
  
</style>
<script>
  document.addEventListener('DOMContentLoaded', () => {
    const cursor = document.getElementById('custom-cursor');
    
    document.addEventListener('mousemove', (e) => {
      cursor.style.left = e.clientX + 'px';
      cursor.style.top = e.clientY + 'px';
    });

    // Optional: Add hover effect scaling if desired, or just generic negative effect (already done by mix-blend-mode)
  });
</script>
"""

# Append this before </body>
content = content.replace("</body>", cursor_html + "\n</body>")

with open(file_path, "w") as f:
    f.write(content)
print("page.html updated: Removed Download Resume, Added Custom Cursor and Animations.")
