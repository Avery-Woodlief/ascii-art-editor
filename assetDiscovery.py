import os

# =========================
# ASSET MODEL / DISCOVERY
# =========================

class AsciiAsset:
    def __init__(self, path, asset_root):
        self.path = path
        self.asset_root = asset_root
        self.rel_path = os.path.relpath(path, asset_root)

        with open(path, "r", encoding="utf-8") as f:
            self.lines = [line.rstrip("\n") for line in f.readlines()]

        if not self.lines:
            self.lines = [""]

        self.height = len(self.lines)
        self.width = max(len(line) for line in self.lines)
        self.lines = [line.ljust(self.width) for line in self.lines]

    def preview_text(self, max_lines=6, max_cols=28):
        cropped = [line[:max_cols] for line in self.lines[:max_lines]]
        return "\n".join(cropped)


def find_asset_files(asset_dir):
    asset_paths = []

    for root, dirs, files in os.walk(asset_dir):
        dirs.sort()
        files.sort()

        for filename in files:
            if filename.startswith("."):
                continue
            if filename.endswith(".py"):
                continue

            full_path = os.path.join(root, filename)
            if os.path.isfile(full_path):
                asset_paths.append(full_path)

    return asset_paths
