from pathlib import Path
import tarfile
import urllib.request

DATA_URL = "https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz"
DATA_DIR = Path("data")
ARCHIVE_PATH = DATA_DIR / "aclImdb_v1.tar.gz"
EXTRACTED_DIR = DATA_DIR / "aclImdb"


def download_and_extract():
    """Download and extract the official Stanford IMDB dataset if needed."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if (EXTRACTED_DIR / "train").exists() and (EXTRACTED_DIR / "test").exists():
        print("Dataset đã tồn tại – bỏ qua tải xuống.")
        return EXTRACTED_DIR

    if not ARCHIVE_PATH.exists():
        print("Đang tải bộ dữ liệu IMDB (~80 MB)...")
        urllib.request.urlretrieve(DATA_URL, ARCHIVE_PATH)

    print("Đang giải nén dữ liệu...")
    with tarfile.open(ARCHIVE_PATH, "r:gz") as tar:
        tar.extractall(path=DATA_DIR)

    print(f"Dataset sẵn sàng tại: {EXTRACTED_DIR}")
    return EXTRACTED_DIR


def load_split(root: Path, split: str):
    """Read pos/neg review text files from official train or test folder."""
    texts, labels = [], []
    split_dir = root / split

    for label_name, label in (("neg", 0), ("pos", 1)):
        folder = split_dir / label_name
        if not folder.exists():
            raise FileNotFoundError(f"Không tìm thấy thư mục dữ liệu: {folder}")

        for file_path in sorted(folder.glob("*.txt")):
            texts.append(file_path.read_text(encoding="utf-8", errors="replace"))
            labels.append(label)

    return texts, labels
