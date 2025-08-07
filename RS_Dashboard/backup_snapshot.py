import os, shutil, zipfile
from datetime import datetime

# ✅ Settings
SOURCE_DIRS = {
    "universe": "configs/active_universe.csv",
    "config": "configs/config.json",
    "dashboard": "outputs/latest_rs_dashboard.csv",
}
BACKUP_DIR = "backups"

# ✅ Create backup folder
date_tag = datetime.now().strftime("%Y_%m_%d_%H%M")
backup_subdir = os.path.join(BACKUP_DIR, f"snapshot_{date_tag}")
os.makedirs(backup_subdir, exist_ok=True)

# ✅ Copy core files into backup dir
for label, src_path in SOURCE_DIRS.items():
    if os.path.exists(src_path):
        shutil.copy(src_path, os.path.join(backup_subdir, f"{label}.csv" if label != "config" else f"{label}.json"))

# ✅ Zip the folder
zip_path = f"{backup_subdir}.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, _, files in os.walk(backup_subdir):
        for file in files:
            file_path = os.path.join(root, file)
            zipf.write(file_path, arcname=os.path.relpath(file_path, backup_subdir))

# ✅ Done
print(f"✅ Snapshot archived to: {zip_path}")
