import os
import re

dir_path = r"c:\Users\rahil\Desktop\FINAL PROJECT\FINAL PROJECT\myproject\frontend\templates"

files_updated = []

for filename in os.listdir(dir_path):
    if filename.endswith(".html"):
        file_path = os.path.join(dir_path, filename)
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except Exception as e:
            print(f"Error reading {filename}: {e}")
            continue

        updated = False

        # 1. Update CSS .footer h3 rule
        # We look for a pattern like .footer h3 { ... font-size: Xpx; ... }
        # Let's find any .footer h3 block and update its font-size
        def replace_css_footer_h3(match):
            block = match.group(0)
            # Replace font-size: 15px (or other sizes) with font-size: 24px
            new_block = re.sub(r"font-size\s*:\s*\d+px", "font-size: 24px", block)
            return new_block

        # Match .footer h3 block (possibly multiline)
        new_content, css_count = re.subn(r"\.footer\s+h3\s*\{[^}]*\}", replace_css_footer_h3, content)
        if css_count > 0:
            content = new_content
            updated = True

        # 2. Update inline h3 style="...font-size:20px;..." in footer
        # Let's find all inline styles on h3 containing font-size:20px or font-size: 20px
        new_content, html_count = re.subn(r"font-size\s*:\s*20px", "font-size:24px", content)
        if html_count > 0:
            content = new_content
            updated = True

        if updated:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)
                files_updated.append((filename, css_count, html_count))
            except Exception as e:
                print(f"Error writing {filename}: {e}")

print("Update completed:")
for file, css, html in files_updated:
    print(f" - {file}: updated {css} CSS rule(s), {html} inline style(s).")
