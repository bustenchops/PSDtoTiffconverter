from PIL import Image
import os

def convert_psd_folder_to_tiff_recursive(root_folder):
    """
    Recursively convert all PSD files in a folder (and subfolders) to TIFF format.
    Saves each TIFF in a 'tiff_converted' subfolder within the same directory as the PSD.
    """
    try:
        if not os.path.isdir(root_folder):
            raise NotADirectoryError(f"Not a valid folder: {root_folder}")

        # Collect all PSD file paths
        psd_files = []
        for dirpath, _, filenames in os.walk(root_folder):
            for file in filenames:
                if file.lower().endswith(".psd"):
                    psd_files.append(os.path.join(dirpath, file))

        total_files = len(psd_files)
        if total_files == 0:
            print("⚠ No PSD files found in the folder or its subfolders.")
            return

        print(f"📂 Found {total_files} PSD file(s) to convert.\n")

        completed = 0
        for psd_path in psd_files:
            try:
                # Create output folder in the same directory as the PSD
                psd_dir = os.path.dirname(psd_path)
                output_folder = os.path.join(psd_dir, "tiff_converted")
                os.makedirs(output_folder, exist_ok=True)

                # Output TIFF path
                tiff_path = os.path.join(output_folder, os.path.splitext(os.path.basename(psd_path))[0] + ".tiff")

                # Open and convert
                with Image.open(psd_path) as img:
                    img = img.convert("RGB")  # Flatten layers
                    img.save(tiff_path, format="TIFF", compression="tiff_deflate")

                completed += 1
                print(f"✅ Converted ({completed}/{total_files}): {psd_path}")

            except Exception as e:
                print(f"❌ Failed to convert {psd_path}: {e}")

        print(f"\n🎯 Conversion complete: {completed}/{total_files} files successfully converted.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    folder = input("Enter the root folder path containing PSD files: ").strip()
    convert_psd_folder_to_tiff_recursive(folder)
