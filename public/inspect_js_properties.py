js_path = 'edge-impulse-standalone.js'
with open(js_path, 'r', encoding='utf-8') as f:
    content = f.read()

import re
# Find all occurrences of '.property(' or similar in the file
matches = re.finditer(r'\.property\s*\(\s*[\'"]([^\'"]+)[\'"]', content)
properties = set()
for m in matches:
    properties.add(m.group(1))

print("Found bound properties:")
for p in sorted(properties):
    print("  ", p)
