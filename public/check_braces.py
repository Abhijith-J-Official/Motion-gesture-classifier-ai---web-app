with open('C:\\Users\\abhij\\.gemini\\antigravity\\scratch\\gesture-classifier-app\\public\\index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find the script block
import re
scripts = re.findall(r'<script>(.*?)</script>', html, re.DOTALL)
print(f"Number of script blocks: {len(scripts)}")

for idx, script in enumerate(scripts):
    print(f"\nAnalyzing script block {idx+1}:")
    
    # Check braces count
    open_curly = script.count('{')
    close_curly = script.count('}')
    open_paren = script.count('(')
    close_paren = script.count(')')
    open_bracket = script.count('[')
    close_bracket = script.count(']')
    
    print(f"  Curly braces: Open={open_curly}, Close={close_curly} (Diff={open_curly - close_curly})")
    print(f"  Parentheses:  Open={open_paren}, Close={close_paren} (Diff={open_paren - close_paren})")
    print(f"  Square brackets: Open={open_bracket}, Close={close_bracket} (Diff={open_bracket - close_bracket})")
