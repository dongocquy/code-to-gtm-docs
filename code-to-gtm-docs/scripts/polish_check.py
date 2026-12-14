#!/usr/bin/env python3
"""Kiểm tra văn phong + khóa dữ kiện cho tài liệu GTM, dùng scripts của write-like-an-expert.

Dùng:
  python3 polish_check.py <gtm_dir> [tên_file.md ...]

Với mỗi file trong 3_outputs/ (hoặc các file chỉ định):
  1. Bỏ front matter, [ref:...], [TBD...] khỏi bản viết.
  2. scan_ai_voice.py  : điểm giọng AI (đạt khi < 15, chỉ cảnh báo).
  3. check_framework.py: PAS cho one_pager/pitch_deck, SCQA cho solution_proposal/whitepaper (chỉ cảnh báo).
  4. verify_facts.py   : nguồn = toàn bộ 1_knowledge_base/. Chỉ INVENTED (số/tên không có trong kho)
                         và LOST_NEGATION là lỗi. MISSING bị bỏ qua vì tài liệu chỉ dùng một phần kho.
Thoát mã 1 nếu có INVENTED / LOST_NEGATION.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

VENDOR = Path(__file__).resolve().parent / "vendor" / "write-like-an-expert"
FRAMEWORK = {
    "01_one_pager": "PAS",
    "02_pitch_deck": "PAS",
    "05_solution_proposal": "SCQA",
    "06_whitepaper": "SCQA",
}


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(VENDOR / script), *args], capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def clean(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            text = parts[2]
    text = re.sub(r"\s*\[ref:[^\]]*\]", "", text)
    text = re.sub(r"\[TBD[^\]]*\]", "", text)
    return text


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    root = Path(args[0])
    kb = root / "1_knowledge_base"
    out = root / "3_outputs"
    names = args[1:] or [p.name for p in sorted(out.glob("*.md"))]
    if not (VENDOR / "verify_facts.py").exists():
        print("Thiếu scripts/vendor/write-like-an-expert")
        sys.exit(2)
    kb_text = "\n".join(re.sub(r"\[ref:[^\]]*\]", "", p.read_text(encoding="utf-8")) for p in sorted(kb.rglob("*.md")))
    failed = False
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "kb.md"
        src.write_text(kb_text, encoding="utf-8")
        for name in names:
            p = out / name
            body = Path(td) / f"body_{name}"
            body.write_text(clean(p.read_text(encoding="utf-8")), encoding="utf-8")
            print(f"== {name}")
            _, o, _ = run("scan_ai_voice.py", str(body), "--json")
            try:
                d = json.loads(o)
                tag = "ok  " if d["passed"] else "WARN"
                print(f"  {tag} giọng AI: {d['score']} (đạt < 15)")
                for f in d.get("findings", [])[:8]:
                    print(f"       - {f}")
            except Exception:
                print("  WARN không đọc được kết quả scan_ai_voice")
            fw = FRAMEWORK.get(p.stem)
            if fw:
                _, o, _ = run("check_framework.py", str(body), "--framework", fw, "--json")
                try:
                    d = json.loads(o)
                    score = d.get("score")
                    print(f"  {'ok  ' if d.get('passed') else 'WARN'} khung {fw}: {score} (đạt ≥ 75, chỉ tham khảo với tài liệu dạng bảng/slide)")
                except Exception:
                    print(f"  WARN không đọc được kết quả check_framework {fw}")
            _, o, _ = run("verify_facts.py", str(src), str(body), "--json")
            try:
                d = json.loads(o)
                bad = [i for i in d["issues"] if i["type"] in ("INVENTED", "LOST_NEGATION")]
                if not bad:
                    print("  ok   dữ kiện: không có số/tên ngoài kho tri thức")
                for i in bad:
                    failed = True
                    print(f"  ERROR {i['type']} {i['value']}: {i['note']}")
            except Exception:
                failed = True
                print("  ERROR không đọc được kết quả verify_facts")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
