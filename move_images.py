import shutil
import os

source_1 = "/Users/reyhan/.gemini/antigravity/brain/a99b11c5-570b-4d60-8280-4a4e2a91d33c/uploaded_image_1_1767200107406.png"
source_2 = "/Users/reyhan/.gemini/antigravity/brain/a99b11c5-570b-4d60-8280-4a4e2a91d33c/uploaded_image_2_1767200107406.png"

dest_dir = "assets"
if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

shutil.copy(source_1, os.path.join(dest_dir, "shail-chat-mac.png"))
shutil.copy(source_2, os.path.join(dest_dir, "shail-analytics-win.png"))

print("Images copied successfully.")
