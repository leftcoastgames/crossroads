import json
import os
import re
import yaml

def sanitize_filename(name):
    """Remove invalid characters for Windows/Mac/Linux filenames."""
    return re.sub(r'[\\/*?:"<>|]', "", name.strip())

def extract_lorebook(json_path, output_dir):
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Map category IDs to names
    categories = {cat['id']: cat['name'] for cat in data.get('categories', [])}

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for entry in data.get('entries', []):
        display_name = entry.get('displayName', 'Unnamed Entry').strip()
        keys = entry.get('keys', [])
        text = entry.get('text', '')
        cat_id = entry.get('category', 'uncategorized')
        category_name = categories.get(cat_id, 'Uncategorized')

        # Clean up the text body (strip leading 'name: ...' if it exists to avoid duplication)
        if text.lower().startswith('name:'):
            text = '\n'.join(text.split('\n')[1:]).strip()

        # Create folder structure
        folder_path = os.path.join(output_dir, sanitize_filename(category_name))
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        # Prepare YAML frontmatter
        frontmatter = {
            'tags': ['lorebook', sanitize_filename(category_name).lower().replace(' ', '-')],
            'keys': keys
        }
        yaml_str = yaml.dump(frontmatter, default_flow_style=False, sort_keys=False)

        # Combine into final Markdown string
        md_content = f"---\n{yaml_str}---\n\n# {display_name}\n\n{text}\n"

        # Write file
        filename = sanitize_filename(display_name) + ".md"
        filepath = os.path.join(folder_path, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)

    print(f"Successfully extracted {len(data.get('entries', []))} entries to '{output_dir}'.")

# --- USAGE ---
# Change these paths to match your computer
json_file_path = "lorebook.txt"
output_vault_path = "./"

extract_lorebook(json_file_path, output_vault_path)
