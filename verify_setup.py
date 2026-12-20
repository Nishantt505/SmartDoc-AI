
import importlib
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

REQUIRED_PACKAGES = [
    "streamlit",
    "langchain_core",
    "langchain_text_splitters",
    "langchain_chroma",
    "langchain_huggingface",
    "langchain_ollama",
    "chromadb",
    "sentence_transformers",
    "pypdf",
    "dotenv"
]


def check_python():
    print("\nChecking Python version...")

    if sys.version_info >= (3, 10):
        print("[PASS] Python version:", sys.version.split()[0])
        return True

    print("[FAIL] Python 3.10 or above is required.")
    return False


def check_packages():
    print("\nChecking required packages...")

    missing = []

    for package in REQUIRED_PACKAGES:
        try:
            importlib.import_module(package)
            print("[PASS]", package)
        except ImportError:
            print("[FAIL]", package)
            missing.append(package)

    if missing:
        print("\nInstall missing packages using:")
        print("python -m pip install -r requirements.txt")
        return False

    return True


def check_sample_pdfs():
    print("\nChecking sample PDF documents...")

    folder = PROJECT_ROOT / "data" / "sample_documents"

    if not folder.exists():
        print("[WARNING] Sample documents folder not found.")
        return True

    pdf_files = list(folder.glob("*.pdf"))

    if pdf_files:
        print("[PASS]", len(pdf_files), "PDF file(s) found.")
        return True

    print("[WARNING] No sample PDF files found.")
    return True


def main():
    print("=" * 45)
    print("       SMARTDOC AI SETUP VERIFICATION")
    print("=" * 45)

    checks = [
        check_python(),
        check_packages(),
        check_sample_pdfs()
    ]

    passed = sum(checks)
    total = len(checks)

    print("\n" + "=" * 45)
    print(f"Verification Result: {passed}/{total} checks passed")
    print("=" * 45)

    if passed == total:
        print("\nSmartDoc AI setup looks good!")
    else:
        print("\nPlease fix the failed checks before running the app.")


if __name__ == "__main__":
    main()
