import os
import re

def strip_links(vault_path):
    # This regex matches both [[Note Name]] and [[Note Name|Display Text]]
    # Group 1: The Note Name (before the pipe, if any)
    # Group 2: The Display Text (after the pipe, if any)
    link_pattern = re.compile(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]')

    files_processed = 0
    files_modified = 0

    for root, _, files in os.walk(vault_path):
        for file in files:
            if file.endswith('.md'):
                filepath = os.path.join(root, file)
                files_processed += 1

                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                def replacer(m):
                    note_name = m.group(1)
                    display_text = m.group(2)

                    # If there is display text (after the pipe), keep that
                    if display_text:
                        return display_text

                    # Otherwise, keep the note name itself
                    return note_name

                # Apply the replacement to the entire file
                new_content = link_pattern.sub(replacer, content)

                # Only save if we actually changed something
                if new_content != content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    files_modified += 1

    print(f"Processed {files_processed} Markdown files.")
    print(f"Stripped links from {files_modified} files.")

# --- USAGE ---
vault_path = "./"
strip_links(vault_path)
print("Link stripping complete!")
