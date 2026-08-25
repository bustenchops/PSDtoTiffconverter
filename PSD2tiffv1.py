import os
import shutil


def get_directory(prompt):
    """Prompt until a valid directory is provided."""
    while True:
        path = input(prompt).strip().strip('"')

        if os.path.isdir(path):
            return os.path.abspath(path)

        print("Directory does not exist. Please try again.\n")


def copy_directory_structure(source_dir, target_dir):
    """
    Recreate the folder structure from source_dir under target_dir
    without copying any files.
    """
    os.makedirs(target_dir, exist_ok=True)

    for root, dirs, files in os.walk(source_dir):
        # Determine relative path from source root
        relative_path = os.path.relpath(root, source_dir)

        # Build destination path
        destination_root = os.path.join(target_dir, relative_path)

        # Create the directory
        os.makedirs(destination_root, exist_ok=True)

        # Create subdirectories
        for directory in dirs:
            os.makedirs(
                os.path.join(destination_root, directory),
                exist_ok=True
            )

    print(f"\nDirectory structure copied successfully.")
    print(f"Source: {source_dir}")
    print(f"Target: {target_dir}")


def main():
    print("Directory Structure Copier\n")

    source_dir = get_directory("Enter source directory: ")

    target_dir = input("Enter target directory: ").strip().strip('"')
    target_dir = os.path.abspath(target_dir)

    copy_directory_structure(source_dir, target_dir)


if __name__ == "__main__":
    main()