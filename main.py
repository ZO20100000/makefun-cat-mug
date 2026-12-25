"""Write the innocent-cat artwork to the make.fun entry path.

The sandbox runs this with no network and expects the image at
/output/entry.png. MAKEFUN_OUTPUT_DIR only overrides that directory
for local testing; an empty override falls back to /output.
"""

import os
from pathlib import Path


def main() -> None:
    artwork = Path(__file__).resolve().parent / "artwork.jpg"
    data = artwork.read_bytes()
    if len(data) > 1_048_576:
        raise ValueError("artwork.jpg is larger than 1 MiB")
    if data[:3] != b"\xff\xd8\xff":
        raise ValueError("artwork.jpg is not a JPEG")

    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(override) if override else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.png"
    entry.write_bytes(data)
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
