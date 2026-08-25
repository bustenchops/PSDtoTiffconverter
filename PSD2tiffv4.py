import os
import shutil
from psd_tools import PSDImage


def get_directory(prompt):
    while True:
        path = input(prompt).strip().strip('"')
        if os.path.isdir(path):
            return os.path.abspath(path)
        print("Directory does not exist. Please try again.\n")


def process_directory(source_dir, target_dir):

    os.makedirs(target_dir, exist_ok=True)

    # ------------------------------------------------------------------
    # Count PSD files
    # ------------------------------------------------------------------
    total_psd_found = 0

    for root, _, files in os.walk(source_dir):
        total_psd_found += sum(
            1 for f in files if f.lower().endswith(".psd")
        )

    print(f"\nTotal PSD files found: {total_psd_found}")

    # ------------------------------------------------------------------
    # Convert PSD files
    # ------------------------------------------------------------------
    total_psd_completed = 0
    total_psd_failed = 0

    print("\n=== PHASE 1 : PSD -> TIFF CONVERSION ===\n")

    for root, _, files in os.walk(source_dir):

        psd_files = [
            f for f in files
            if f.lower().endswith(".psd")
        ]

        if not psd_files:
            continue

        relative_path = os.path.relpath(root, source_dir)
        target_root = os.path.join(target_dir, relative_path)

        os.makedirs(target_root, exist_ok=True)

        print(f"\nFolder: {root}")
        print(f"PSD files found: {len(psd_files)}")

        folder_completed = 0

        for filename in psd_files:

            source_file = os.path.join(root, filename)

            target_file = os.path.join(
                target_root,
                os.path.splitext(filename)[0] + ".tif"
            )

            try:
                psd = PSDImage.open(source_file)
                image = psd.composite()
                image.save(target_file, format="TIFF")

                total_psd_completed += 1
                folder_completed += 1

                print(
                    f"Converted "
                    f"({folder_completed}/{len(psd_files)}) "
                    f"{filename}"
                )

            except Exception as e:
                total_psd_failed += 1
                print(f"FAILED: {filename} ({e})")

        print(
            f"Folder complete: "
            f"{folder_completed}/{len(psd_files)}"
        )

        print(
            f"Overall progress: "
            f"{total_psd_completed}/{total_psd_found}"
        )

    # ------------------------------------------------------------------
    # Copy non-PSD files
    # ------------------------------------------------------------------
    print("\n=== PHASE 2 : COPYING NON-PSD FILES ===\n")

    total_other_found = 0
    total_other_copied = 0
    total_other_failed = 0

    for root, _, files in os.walk(source_dir):

        relative_path = os.path.relpath(root, source_dir)
        target_root = os.path.join(target_dir, relative_path)

        os.makedirs(target_root, exist_ok=True)

        non_psd_files = [
            f for f in files
            if not f.lower().endswith(".psd")
        ]

        if not non_psd_files:
            continue

        total_other_found += len(non_psd_files)

        print(f"\nFolder: {root}")
        print(f"Non-PSD files found: {len(non_psd_files)}")

        for filename in non_psd_files:

            source_file = os.path.join(root, filename)
            target_file = os.path.join(target_root, filename)

            try:
                shutil.copy2(source_file, target_file)

                total_other_copied += 1

                print(
                    f"Copied "
                    f"({total_other_copied}/{total_other_found}) "
                    f"{filename}"
                )

            except Exception as e:
                total_other_failed += 1
                print(f"FAILED: {filename} ({e})")

    # ------------------------------------------------------------------
    # Final Summary
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("FINAL SUMMARY")
    print("=" * 70)

    print("\nPSD -> TIFF")
    print(f"Found     : {total_psd_found}")
    print(f"Converted : {total_psd_completed}")
    print(f"Failed    : {total_psd_failed}")

    print("\nOther Files")
    print(f"Found     : {total_other_found}")
    print(f"Copied    : {total_other_copied}")
    print(f"Failed    : {total_other_failed}")


def main():

    print("PSD Conversion and File Copy Utility\n")

    source_dir = get_directory(
        "Enter source directory: "
    )

    target_dir = input(
        "Enter target directory: "
    ).strip().strip('"')

    process_directory(
        source_dir,
        os.path.abspath(target_dir)
    )


if __name__ == "__main__":
    main()