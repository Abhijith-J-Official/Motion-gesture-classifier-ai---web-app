import os

js_path = 'edge-impulse-standalone.js'
with open(js_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
for i, line in enumerate(lines):
    if 'get_properties' in line or 'emcc_classification_properties_t' in line:
        print(f"Line {i+1}: {line.strip()[:120]}")
