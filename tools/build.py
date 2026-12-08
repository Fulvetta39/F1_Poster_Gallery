"""Build index.html from src/template.html plus the data files.

  python3 tools/build.py
"""
import base64, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
t = (root / "src/template.html").read_text(encoding="utf-8")
t = (t.replace("__FONT__", base64.b64encode((root / "data/archivo.woff2").read_bytes()).decode())
      .replace("__TRACKS__", (root / "data/tracks.json").read_text(encoding="utf-8"))
      .replace("__RESULTS__", (root / "data/results.json").read_text(encoding="utf-8").replace("<", "\\u003c")))
(root / "index.html").write_text(t, encoding="utf-8")
print("wrote index.html")
