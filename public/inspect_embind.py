js_path = 'edge-impulse-standalone.js'
with open(js_path, 'r', encoding='utf-8') as f:
    content = f.read()

import re
# Find all occurrences of emcc_class_properties_t or property definitions
# Emscripten uses class_<emcc_classification_properties_t>("emcc_classification_properties_t") in C++
# which compiles in JS to registering properties, e.g. using .property("name", ...)
# Or look for function emcc_class_properties_t
matches = re.finditer(r'function\s+emcc_class_properties_t', content)
for m in matches:
    start = max(0, m.start() - 100)
    end = min(len(content), m.end() + 1000)
    print("--- emcc_class_properties_t FUNCTION CONTEXT ---")
    print(content[start:end])
    print("-------------------------------------------------")
