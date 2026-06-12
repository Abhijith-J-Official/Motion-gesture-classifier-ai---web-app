import re

wasm_path = 'edge-impulse-standalone.wasm'
with open(wasm_path, 'rb') as f:
    data = f.read()

# Find all ASCII strings of length 3 or more
strings = re.findall(b'[a-zA-Z0-9_/\\-.]{3,}', data)
# Convert bytes to string
strings = [s.decode('ascii', errors='ignore') for s in strings]

print(f"Total strings found: {len(strings)}")

# Look for specific keywords
keywords = ['acc', 'axis', 'sensor', 'frequency', 'interval', 'window', 'circle', 'wave', 'idle']
found_keywords = {}
for kw in keywords:
    matches = [s for s in strings if kw.lower() in s.lower()]
    found_keywords[kw] = matches[:15] # first 15 matches

for kw, matches in found_keywords.items():
    print(f"\n--- Matches for keyword '{kw}' (total: {len([s for s in strings if kw.lower() in s.lower()])}) ---")
    for m in matches:
        print(f"  {m}")
