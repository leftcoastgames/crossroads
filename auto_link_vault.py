import os
import re
import yaml

def get_vault_targets(vault_path):
    """Scans the vault and returns a dictionary mapping lowercase keys to note names."""
    key_to_note = {}
    for root, _, files in os.walk(vault_path):
        for file in files:
            if file.endswith('.md'):
                note_name = file[:-3]
                filepath = os.path.join(root, file)

                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract YAML frontmatter
                match = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
                if match:
                    try:
                        fm = yaml.safe_load(match.group(1))
                        if fm and 'keys' in fm:
                            for key in fm['keys']:
                                # Only link keys that are 3+ chars to avoid linking "an", "ho", etc.
                                if len(key) >= 3:
                                    # If multiple notes share a key, keep the longest note name
                                    if key.lower() not in key_to_note or len(note_name) > len(key_to_note[key.lower()]):
                                        key_to_note[key.lower()] = note_name
                    except yaml.YAMLError:
                        pass

                # Also allow linking by the note's actual filename
                if len(note_name) >= 3:
                    if note_name.lower() not in key_to_note or len(note_name) > len(key_to_note[note_name.lower()]):
                        key_to_note[note_name.lower()] = note_name

    return key_to_note

def auto_link_vault(vault_path):
    key_to_note = get_vault_targets(vault_path)
    print(f"Found {len(key_to_note)} unique keywords to link.")

    # Sort keys by length descending so "Latian Empire" is matched before "Latian"
    sorted_keys = sorted(key_to_note.keys(), key=len, reverse=True)

    # Create a regex that matches EITHER an existing wikilink OR any of our keywords
    # Group 1: Existing Wikilink -> we will skip this
    # Group 2: Keyword -> we will link this
    key_pattern = r'\b(' + '|'.join(re.escape(k) for k in sorted_keys) + r')\b'
    combined_pattern = r'(\[\[[^\]]+\]\])|' + key_pattern

    regex = re.compile(combined_pattern, re.IGNORECASE)

    for root, _, files in os.walk(vault_path):
        for file in files:
            if file.endswith('.md'):
                filepath = os.path.join(root, file)

                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Split frontmatter and body so we only edit the body
                match = re.match(r'^(---\n.*?\n---\n)(.*)$', content, re.DOTALL)
                if not match:
                    continue

                fm = match.group(1)
                body = match.group(2)

                # Split body to skip the H1 header (first line)
                lines = body.split('\n', 1)
                if len(lines) == 2:
                    header = lines[0] + '\n'
                    rest_of_body = lines[1]
                else:
                    header = ''
                    rest_of_body = body

                used_keys = set()

                def replacer(m):
                    # If it's an existing wikilink (Group 1), return it untouched
                    if m.group(1):
                        return m.group(1)

                    # Otherwise, it's a keyword match (Group 2)
                    matched_text = m.group(2)
                    matched_key = matched_text.lower()

                    # If we already linked this keyword in this file, skip it
                    if matched_key in used_keys:
                        return matched_text

                    # Mark as used so we only link the first occurrence
                    used_keys.add(matched_key)
                    note_name = key_to_note[matched_key]

                    # Return the Obsidian wikilink
                    if note_name.lower() == matched_text.lower():
                        return f'[[{note_name}]]'
                    else:
                        return f'[[{note_name}|{matched_text}]]'

                # Run the replacement
                new_body = regex.sub(replacer, rest_of_body)

                if new_body != rest_of_body:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(fm + header + new_body)
                    print(f"Updated links in: {file}")

# --- USAGE ---
vault_path = "./"
auto_link_vault(vault_path)
print("Auto-linking complete!")
