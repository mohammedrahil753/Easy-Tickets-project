import os
import re

# Directories to process
directories = [
    r"c:\Users\rahil\Desktop\FINAL PROJECT\FINAL PROJECT\myproject\frontend\templates",
    r"c:\Users\rahil\Desktop\FINAL PROJECT\FINAL PROJECT\myproject\backend\templates"
]

files_updated = []

def add_nunito_import(content):
    # First, replace any existing family=Outfit, family=Inter, or family=Poppins imports with Nunito
    content = re.sub(r"family=Outfit:wght@[0-9.;\.\s]+", "family=Nunito:wght@300..800", content)
    content = re.sub(r"family=Outfit", "family=Nunito:wght@300..800", content)
    content = re.sub(r"family=Inter:wght@[0-9.;\.\s]+", "family=Nunito:wght@300..800", content)
    content = re.sub(r"family=Inter", "family=Nunito:wght@300..800", content)
    content = re.sub(r"family=Poppins:wght@[0-9.;\.\s]+", "family=Nunito:wght@300..800", content)
    content = re.sub(r"family=Poppins", "family=Nunito:wght@300..800", content)
    
    # Double-quoted href
    def repl(match):
        url = match.group(1)
        if "family=Dancing+Script" in url and "family=Nunito" not in url:
            if "display=swap" in url:
                new_url = url.replace("display=swap", "family=Nunito:wght@300..800&display=swap")
            else:
                new_url = url + "&family=Nunito:wght@300..800"
            return f'href="{new_url}"'
        return match.group(0)

    content = re.sub(r'href="(https://fonts\.googleapis\.com/css2\?[^"]+)"', repl, content)

    # Single-quoted href
    def repl_single(match):
        url = match.group(1)
        if "family=Dancing+Script" in url and "family=Nunito" not in url:
            if "display=swap" in url:
                new_url = url.replace("display=swap", "family=Nunito:wght@300..800&display=swap")
            else:
                new_url = url + "&family=Nunito:wght@300..800"
            return f"href='{new_url}'"
        return match.group(0)

    content = re.sub(r"href='(https://fonts\.googleapis\.com/css2\?[^']+)'", repl_single, content)
    return content

def preserve_logo_font(content):
    # Keep cursive font-family ONLY for EASY and Tickets logo paragraphs
    def repl_p(match):
        full_match = match.group(0)
        quote = match.group(1)
        style_part = match.group(2)
        inner_content = match.group(3)
        
        stripped = inner_content.strip().lower()
        if stripped in ('easy', 'tickets'):
            new_style = re.sub(
                r"font-family\s*:\s*['\"]Dancing Script['\"]\s*,\s*cursive",
                "font-family: '__LOGO_FONT__'",
                style_part,
                flags=re.IGNORECASE
            )
            original_style_attr = f'style={quote}{style_part}{quote}'
            new_style_attr = f'style={quote}{new_style}{quote}'
            return full_match.replace(original_style_attr, new_style_attr)
        return full_match

    content = re.sub(
        r'<p\s+style=([\'"])(.*?)\1\s*>(.*?)</p>',
        repl_p,
        content,
        flags=re.DOTALL | re.IGNORECASE
    )
    return content

def preserve_sidebar_logo(content):
    # Keep cursive font-family for admin sidebar logo text CSS rule
    def repl_sidebar(match):
        block = match.group(1)
        new_block = re.sub(
            r"font-family\s*:\s*['\"]Dancing Script['\"]\s*,\s*cursive",
            "font-family: '__LOGO_FONT__'",
            block
        )
        return new_block
    return re.sub(
        r"(\.admin-sidebar-logo-text\s*\{[^}]*font-family\s*:\s*['\"]Dancing Script['\"]\s*,\s*cursive;?[^}]*\})",
        repl_sidebar,
        content,
        flags=re.DOTALL
    )

print("Starting template font replacement to 'Nunito'...")
for dir_path in directories:
    if not os.path.exists(dir_path):
        continue
    for filename in os.listdir(dir_path):
        if filename.endswith(".html"):
            file_path = os.path.join(dir_path, filename)
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    original_content = f.read()
            except Exception as e:
                print(f"Error reading {filename}: {e}")
                continue

            content = original_content

            # 1. Update font imports to include Nunito
            content = add_nunito_import(content)

            # 2. Preserve EASY / Tickets logo elements
            content = preserve_logo_font(content)
            content = preserve_sidebar_logo(content)

            # 3. Replace all other occurrences of Dancing Script, Outfit, Inter, or Poppins with Nunito
            content = re.sub(
                r"['\"]Dancing Script['\"]\s*,\s*cursive",
                "'Nunito', sans-serif",
                content
            )
            content = re.sub(
                r"['\"]Outfit['\"]\s*,\s*sans-serif",
                "'Nunito', sans-serif",
                content
            )
            content = re.sub(
                r"['\"]Inter['\"]\s*,\s*sans-serif",
                "'Nunito', sans-serif",
                content
            )
            content = re.sub(
                r"['\"]Poppins['\"]\s*,\s*sans-serif",
                "'Nunito', sans-serif",
                content
            )

            # 4. Restore preserved logo font
            content = content.replace("'__LOGO_FONT__'", "'Dancing Script', cursive")
            content = content.replace("__LOGO_FONT__", "'Dancing Script', cursive")

            if content != original_content:
                try:
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(content)
                    files_updated.append(file_path)
                except Exception as e:
                    print(f"Error writing {filename}: {e}")

print(f"\nUpdate completed. Successfully updated {len(files_updated)} templates.")
for f_path in files_updated:
    print(f" - {os.path.basename(f_path)}")
