import os, shutil

def copy_static_website(static: str, public: str):
    if os.path.exists(public):
        shutil.rmtree(public)

    os.mkdir(public)

    for content in os.listdir(static):
        from_path = os.path.join(static, content)
        to_path = os.path.join(public, content)

        if os.path.isfile(from_path):
            shutil.copy(from_path, to_path)
            print(f"Copying files from {from_path} to {to_path}")
        else:
            print(f"Copying directory from {from_path} to {to_path}")
            copy_static_website(from_path, to_path)
