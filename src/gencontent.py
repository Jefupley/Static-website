import os
from markdown_to_blocks import extract_title, markdown_to_html_node
from pathlib import Path

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Reading content from {from_path} and template from {template_path} to generate page in {dest_path}")
    with open(from_path) as file:
        content = file.read()

    with open(template_path) as file:
        template = file.read()

    title = extract_title(content)

    html_node = markdown_to_html_node(content)

    full_content = html_node.to_html()

    title_change = template.replace("{{ Title }}", title)
    content_change = title_change.replace("{{ Content }}", full_content)
    src_change = content_change.replace('src="/', f'src="{basepath}')
    href_change = src_change.replace('href="/', f'href="{basepath}')


    parent = os.path.dirname(dest_path)

    if parent:
        os.makedirs(parent, exist_ok = True)

    with open(dest_path, "w") as file:
        file.write(href_change)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    content_path = os.listdir(dir_path_content)

    for path in content_path:
        full_path = os.path.join(dir_path_content, path)
        dest_path = os.path.join(dest_dir_path, path)

        if os.path.isfile(full_path):
            write_path = Path(dest_path).with_suffix(".html")
            generate_page(full_path, template_path, write_path, basepath)
        else:
            generate_pages_recursive(full_path, template_path, dest_path, basepath)

