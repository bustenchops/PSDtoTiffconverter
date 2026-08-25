from PIL import Image
import os

def convert_psd_folder_to_tiff(folder_path):
    """
    Convert all PSD files in a folder to TIFF format and save them in a subfolder.
    Shows total count and progress.
    """
    try:
        # Validate folder
        if not os.path.isdir(folder_path):
            raise NotADirectoryError(f"Not a valid folder: {folder_path}")

        # Create output subfolder
        output_folder = os.path.join(folder_path, "tiff_exports")
        os.makedirs(output_folder, exist_ok=True)

        # Find PSD files
        psd_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".psd")]
        total_files = len(psd_files)

        if total_files == 0:
            print("⚠ No PSD files found in the folder.")
            return

        print(f"📂 Found {total_files} PSD file(s) to convert.\n")

        # Process each PSD file
        completed = 0
        for psd_file in psd_files:
            psd_path = os.path.join(folder_path, psd_file)
            tiff_path = os.path.join(output_folder, os.path.splitext(psd_file)[0] + ".tiff")

            try:
                with Image.open(psd_path) as img:
                    img = img.convert("RGB")  # Flatten layers
                    img.save(tiff_path, format="TIFF", compression="tiff_deflate")
                completed += 1
                print(f"✅ Converted ({completed}/{total_files}): {psd_file}")
            except Exception as e:
                print(f"❌ Failed to convert {psd_file}: {e}")

        print(f"\n🎯 Conversion complete: {completed}/{total_files} files successfully converted.")
        print(f"📁 All TIFF files saved in: {output_folder}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    folder = input("Enter the folder path containing PSD files: ").strip()
    convert_psd_folder_to_tiff(folder)
