import os
import re

TEMPLATES_DIR = r"c:\Users\rahil\Desktop\FINAL PROJECT\FINAL PROJECT\myproject\frontend\templates"

TARGET_STYLE_REGEX = re.compile(
    r"\.profile\s+img\s*\{\s*height:\s*30px;?\s*\}\s*"
    r"\.profile\s+a\s*\{[^{}]+?\}\s*"
    r"\.profile\s+h3\s*\{[^{}]+?\}\s*"
    r"\.profile\s+a:hover\s*\{[^{}]+?\}",
    re.DOTALL
)

REPLACEMENT_STYLE = """.profile img {
            height: 30px;
            transition: transform 0.3s ease;
        }
        .profile a {
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
            color: #fff;
            text-decoration: none;
            transition: all 0.3s ease;
        }
        .profile h3 {
            margin: 0;
            font-size: 18px;
            font-family: 'Dancing Script', cursive;
            color: #fff;
            transition: color 0.3s ease;
        }
        .profile a:hover {
            transform: translateY(-3px);
        }
        .profile a:hover img {
            transform: scale(1.1);
        }
        .profile a:hover h3 {
            color: #d3a307;
        }"""

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Try custom regex matching
    new_content, count = TARGET_STYLE_REGEX.subn(REPLACEMENT_STYLE, content)
    if count > 0:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated: {os.path.basename(filepath)}")
        return True
    
    # Fallback to direct replacement of a:hover rules if formatted differently
    # Let's search for .profile rules and replace them manually if not matching regex
    return False

def main():
    print("Scanning templates...")
    for filename in os.listdir(TEMPLATES_DIR):
        if filename.endswith(".html"):
            filepath = os.path.join(TEMPLATES_DIR, filename)
            update_file(filepath)

if __name__ == "__main__":
    main()
