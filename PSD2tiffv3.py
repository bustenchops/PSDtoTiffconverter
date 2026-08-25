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

    total_found = 0
    total_completed = 0
    total_failed = 0

    # First pass - count all PSD files
    for root, _, files in os.walk(source_dir):
        total_found += sum(
            1 for f in files
            if f.lower().endswith(".psd")
        )

    print(f"\nTotal PSD files found: {total_found}\n")

    # Second pass - process files
    for root, dirs, files in os.walk(source_dir):

        psd_files = [
            f for f in files
            if f.lower().endswith(".psd")
        ]

        if not psd_files:
            continue

        relative_path = os.path.relpath(root, source_dir)
        target_root = os.path.join(target_dir, relative_path)

        os.makedirs(target_root, exist_ok=True)

        folder_completed = 0
        folder_failed = 0

        print("\n" + "=" * 80)
        print(f"Folder : {root}")
        print(f"PSD Files Found : {len(psd_files)}")
        print("=" * 80)

        for index, filename in enumerate(psd_files, start=1):

            source_file = os.path.join(root, filename)

            tiff_name = os.path.splitext(filename)[0] + ".tif"
            target_file = os.path.join(target_root, tiff_name)

            try:
                print(
                    f"[Folder {index}/{len(psd_files)}] "
                    f"Converting: {filename}"
                )

                psd = PSDImage.open(source_file)
                image = psd.composite()

                image.save(target_file, format="TIFF")

                folder_completed += 1
                total_completed += 1

                print("   SUCCESS")

            except Exception as e:
                folder_failed += 1
                total_failed += 1

                print(f"   FAILED: {e}")

            print(
                f"   Folder Progress : "
                f"{folder_completed}/{len(psd_files)} completed"
            )

            print(
                f"   Overall Progress: "
                f"{total_completed}/{total_found} completed"
            )

        print("\nFolder Summary")
        print(f"  Found     : {len(psd_files)}")
        print(f"  Completed : {folder_completed}")
        print(f"  Failed    : {folder_failed}")

    print("\n" + "=" * 80)
    print("FINAL SUMMARY")
    print("=" * 80)
    print(f"Total PSD Files Found : {total_found}")
    print(f"Completed             : {total_completed}")
    print(f"Failed                : {total_failed}")


def main():
    print("PSD → TIFF Converter\n")

    source_dir = get_directory("Enter source directory: ")

    target_dir = input(
        "Enter target directory: "
    ).strip().strip('"')

    convert_psds_to_tiff(
        source_dir,
        os.path.abspath(target_dir)
    )


if __name__ == "__main__":
    main()