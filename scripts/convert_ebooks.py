#!/usr/bin/env python3
import subprocess
import os
import glob

ebook_dir = os.path.expanduser("~/Downloads/readlist 2024P1")
output_dir = os.path.expanduser("~/.openclaw/workspace/knowledge/电子书")
calibre = "/Applications/calibre.app/Contents/MacOS/ebook-convert"

# Get all ebook files
ebooks = []
for ext in ['*.mobi', '*.epub', '*.azw3']:
    ebooks.extend(glob.glob(os.path.join(ebook_dir, ext)))

print(f"Found {len(ebooks)} ebooks")

count = 0
for i, ebook in enumerate(ebooks):
    basename = os.path.basename(ebook)
    ext = os.path.splitext(basename)[1]
    
    # Use simple number naming
    output_file = os.path.join(output_dir, f"ebook_{i+1:03d}{ext}.txt")
    
    # Also create a name mapping file
    name_file = os.path.join(output_dir, f"ebook_{i+1:03d}_name.txt")
    
    try:
        result = subprocess.run(
            [calibre, ebook, output_file, "--txt-line_length", "0"],
            capture_output=True,
            timeout=120
        )
        if result.returncode == 0 and os.path.exists(output_file):
            size = os.path.getsize(output_file)
            print(f"OK: ebook_{i+1:03d} - {basename[:40]}... ({size} bytes)")
            # Save original name
            with open(name_file, 'w') as f:
                f.write(basename)
            count += 1
        else:
            print(f"FAIL: ebook_{i+1:03d} - {basename[:40]}")
    except Exception as e:
        print(f"ERROR: ebook_{i+1:03d} - {e}")

print(f"\nDone! Converted {count} books")
