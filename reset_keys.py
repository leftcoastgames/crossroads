import os
import re
import yaml

def reset_keys(vault_path):
    files_processed = 0
    files_modified = 0

    for root, _, files in os.walk(vault_path):
        for file in files:
            if file.endswith('.md'):
                note_name = file[:-3] # Filename without the .md extension
                filepath = os.path.join(root, file)
                files_processed += 1

                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Split into frontmatter and body
                # Group 1: Opening "---\n"
                # Group 2: YAML content
                # Group 3: Closing "\n---\n"
                # Group 4: Body text
                match = re.match(r'^(---\n)(.*?)(\n---\n)(.*)$', content, re.DOTALL)
                if not match:
                    # No frontmatter found, skip
                    continue

                fm_start = match.group(1)
                fm_str = match.group(2)
                fm_end = match.group(3)
                body = match.group(4)

                try:
                    fm_dict = yaml.safe_load(fm_str)
                except yaml.YAMLError:
                    # If YAML is broken, skip to avoid destroying the file
                    continue

                if not isinstance(fm_dict, dict):
                    fm_dict = {}

                # Check if we actually need to make changes
                current_keys = fm_dict.get('keys', [])
                if current_keys == [note_name]:
                    continue

                # Reset keys to just the note name
                fm_dict['keys'] = [note_name]

                # Dump the YAML back to string (sort_keys=False keeps original order)
                new_fm_str = yaml.dump(fm_dict, default_flow_style=False, sort_keys=False)

                # Reassemble the file
                new_content = fm_start + new_fm_str + fm_end + body

                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                files_modified += 1

    print(f"Processed {files_processed} Markdown files.")
    print(f"Reset keys in {files_modified} files.")

# --- USAGE ---
vault_path = "./"
reset_keys(vault_path)
print("Key reset complete!")
