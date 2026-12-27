import os
import zipfile


def main():
    os.makedirs("behavior_pack", exist_ok=True)
    os.makedirs("resource_pack", exist_ok=True)

    with zipfile.ZipFile("addon.mcaddon", "w", zipfile.ZIP_DEFLATED) as zf:
        for folder in ("behavior_pack", "resource_pack"):
            for root, _, files in os.walk(folder):
                for file in files:
                    full_path = os.path.join(root, file)
                    zf.write(full_path, arcname=os.path.relpath(full_path, folder))

    print("Готово: addon.mcaddon")


if __name__ == "__main__":
    main()
