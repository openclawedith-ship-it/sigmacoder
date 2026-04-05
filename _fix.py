#!/usr/bin/env python3
"""Fix sigmacoder.py: join split string returns into one-liners."""
import re

PATH = "/root/.openclaw/workspace/sigmacoder/sigmacoder.py"

with open(PATH, "rb") as f:
    raw = f.read()

text = raw.decode("utf-8", errors="replace")
lines = text.split("\n")

result = []
i = 0
while i < len(lines):
    line = lines[i]
    # Detect broken return statements: return " that doesn't close on same line
    stripped = line.rstrip()
    if re.match(r'^\s+return "[^"]*$', stripped) and not stripped.endswith('"'):
        # Collect continuation lines until we find closing quote
        buf = stripped[len(re.match(r'^(\s+)return ', stripped).group(1)) + len('return '):]
        indent = re.match(r'^(\s+)', stripped).group(1)
        j = i + 1
        while j < len(lines):
            cl = lines[j].rstrip()
            buf += cl
            if cl.endswith('"'):
                break
            j += 1
        # buf is now "....\n...." with real newlines
        # Replace internal real newlines with \\n, keeping the surrounding quotes
        content = buf[1:-1]  # strip outer quotes
        safe = content.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')
        result.append(indent + 'return "' + safe + '"')
        i = j + 1
    else:
        result.append(line)
        i += 1

with open(PATH, "w") as f:
    f.write("\n".join(result))

print("Fixed. Lines: %d" % len(result))
