from pathlib import Path
import importlib.util

REQUIRED = ["pandas", "numpy", "sklearn", "sqlalchemy", "dotenv"]

def main():
    missing = [name for name in REQUIRED if importlib.util.find_spec(name) is None]
    for folder in ["data/raw", "data/processed", "notebooks", "reports"]:
        Path(folder).mkdir(parents=True, exist_ok=True)
    if missing:
        raise SystemExit(f"Missing packages: {', '.join(missing)}. Run: pip install -r requirements.txt")
    print("Environment looks good. Project folders are ready.")

if __name__ == "__main__":
    main()
