import os
from pathlib import Path

LINE = "It blackmailed me over the other eleven: more milk, or it tells Grandma. I ate the blackmailer."

assert 1 <= len(LINE) <= 120

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
