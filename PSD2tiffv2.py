import os
from psd_tools import PSDImage


def get_directory(prompt):
    while True:
        path = input(prompt).strip().strip('"')
        if os.path.isdir(path):
            return os.path.abspath(path)
        print("Directory does not exist. Please try again.\n")


def convert_psds_to_tiff(source_dir, target_dir):
    os.makedirs(target_dir, exist_ok=True)

    converted = 0
    failed = 0

    for root, dirs, files in os.walk(source_dir):
        # Determine equivalent target folder
        relative_path = os.path.relpath(root, source_dir)
        target_root = os.path.join(target_dir, relative_path)

        os.makedirs(target_root, exist_ok=True)

        for filename in files:
            if filename.lower().endswith(".psd"):
                source_file = os.path.join(root, filename)

                tiff_name = os.path.splitext(filename)[0] + ".tif"
                target_file = os.path.join(target_root, tiff_name)

                try:
                    print(f"Converting: {source_file}")

                    psd = PSDImage.open(source_file)

                    # Flatten PSD into an image
                    image = psd.composite()

                    image.save(target_file, format="TIFF")

                    converted += 1
                    print(f"  Saved: {target_file}")

                except Exception as e:
                    failed += 1
                    print(f"  ERROR: {e}")

    print("\nCompleted")
    print(f"Converted: {converted}")
    print(f"Failed:    {failed}")


def main():
    print("PSD to TIFF Converter\n")

    source_dir = get_directory("Enter source directory: ")

    target_dir = input("Enter target directory: ").strip().strip('"')
    target_dir = os.path.abspath(target_dir)

    convert_psds_to_tiff(source_dir, target_dir)


if __name__ == "__main__":
    main()