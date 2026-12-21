import os
from pathlib import Path
ENTRY = (
"Five more minutes: I am still in the free trial of today and I have not agreed to the subscription."
)
def main():
    out = Path(os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
