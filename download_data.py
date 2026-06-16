"""Download the iron ore flotation dataset from Kaggle into data/."""
import subprocess
import sys
from pathlib import Path
ds = "edumagalhaes/quality-prediction-in-a-mining-process"
data_dir = Path(__file__).resolve().parent / "data"
def main() -> int:
    data_dir.mkdir(exist_ok=True)
    try:
        subprocess.run(["kaggle", "datasets", "download", "-d", ds, "-p", str(data_dir), "--unzip"],check=True,)
    except FileNotFoundError:
        print("kaggle CLI not found. Install with: pip install kaggle", file=sys.stderr)
        print("Then add your API token at ~/.kaggle/kaggle.json", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as e:
        print(f"Download failed (exit {e.returncode}). Check your Kaggle credentials and dataset access.", file=sys.stderr)
        return e.returncode
    print(f"Dataset downloaded to {data_dir}")
    return
if __name__ == "__main__":
    sys.exit(main())