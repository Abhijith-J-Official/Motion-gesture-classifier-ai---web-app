js_path = 'edge-impulse-standalone.js'
with open(js_path, 'r', encoding='utf-8') as f:
    content = f.read()

import re
# Find where emcc_classification_properties_t is defined and see its properties
# Usually it's registered with embind: register_class or similar, or defined on the prototype
matches = re.findall(r'emcc_classification_properties_t\s*=\s*Module\[\'emcc_classification_properties_t\'\]\s*=\s*(.*?);', content, re.DOTALL)
if matches:
    print("Found definition binding:", matches[0])

# Let's search for emcc_classification_properties_t prototype properties
# Often they look like: defineProperty(proto, 'property_name', ...
proto_matches = re.finditer(r'emcc_classification_properties_t', content)
for m in proto_matches:
    start = max(0, m.start() - 100)
    end = min(len(content), m.end() + 500)
    print("--- CONTEXT ---")
    print(content[start:end])
    print("----------------")
