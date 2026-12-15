#!/usr/bin/env python3
"""Lint .gtm-docs: kiểm tra kho tri thức và tài liệu đầu ra.

Dùng:
  python3 lint_outputs.py <gtm_dir>            # kiểm tra bản nháp
  python3 lint_outputs.py <gtm_dir> --publish  # kiểm tra bản xuất bản sạch (cấm [ref:...])
  python3 lint_outputs.py <gtm_dir> --strip-refs   # xóa [ref: ...] khỏi 3_outputs (sau khi người dùng duyệt)

Thoát mã 1 nếu có lỗi (ERROR). WARN chỉ cần người xem xét.
"""
import re
import sys
from pathlib import Path

BANNED = [
    "hàng đầu", "vượt trội", "đột phá", "thông minh toàn diện", "tối ưu nhất",
    "giải pháp một cửa", "số 1", "số một", "cách mạng", "toàn diện",
    "world-class", "cutting-edge", "best-in-class", "seamless", "revolutionary",
    "state-of-the-art", "leading",
]
ABSOLUTES = [
    "100%", "tuyệt đối", "không bao giờ", "tức thì", "real-time", "thời gian thực", "mọi lúc",
    "không sửa được", "không thể sửa", "không thể bị", "không thể xóa", "không thể truy cập", "không ai",
    "an toàn tuyệt đối", "chống mọi", "ngăn mọi", "luôn luôn", "toàn bộ dữ liệu",
]
# Thuật ngữ nội bộ: cảnh báo trong tài liệu cho CEO/lãnh đạo (one_pager, pitch_deck, catalog)
JARGON = [
    "rls", "fail-closed", "update/delete", "plaintext", "docker compose", "docker-compose", "postgres",
    "redis", "kubernetes", "enum", "jwt", "middleware", "endpoint", "schema", "migration", "append-only",
    "hash chain", "uuid", "sql", "orm", "stack trace",
]
JARGON_DOCS = {"01_one_pager", "02_pitch_deck", "03_product_catalog"}
REPLACEMENT_CHAR = "\ufffd"
TBD_EMPTY = re.compile(r"\[TBD:?\s*(?:[—–-]\s*[^\]]*)?\]")
SECRET_PATTERNS = [
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]?[A-Za-z0-9/+_\-]{12,}"), "possible secret value"),
    (re.compile(r"\b(10|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(\.\d{1,3})?\b"), "internal IP"),
]
NUMBER_CLAIM = re.compile(r"\b\d[\d.,]*\s?(%|ms|giây|phút|giờ|ngày|x\b|lần|triệu|tỷ|user|người dùng|CCU|RPS|TPS|GB|TB)", re.I)
REF = re.compile(r"\s*\[ref:[^\]]*\]")
TBD = re.compile(r"\[TBD[^\]]*\]")
EVIDENCE = re.compile(r"\{(verified|inferred|documented-only)\}")

errors, warns = [], []


def err(f, n, msg):
    errors.append(f"ERROR {f}:{n}: {msg}")


def warn(f, n, msg):
    warns.append(f"WARN  {f}:{n}: {msg}")


def lint_kb(path: Path, root: Path):
    rel = path.relative_to(root)
    lines = path.read_text(encoding="utf-8").splitlines()
    in_code = False
    for i, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for rx, label in SECRET_PATTERNS:
            if rx.search(line):
                err(rel, i, f"{label} trong kho tri thức")
        s = line.strip()
        is_fact = s.startswith("- ") and "ref" not in s.lower()[:0]
        name = path.name
        if name.startswith("mod_") or name in ("02_architecture_infra.md", "03_security_compliance.md", "04_integrations_api.md"):
            if is_fact and not s.startswith("- [ ]") and len(s) > 25:
                if "[ref:" not in s and "[TBD" not in s and "status:" not in s:
                    warn(rel, i, "mục sự thật không có [ref:...]")
                elif "[ref:" in s and not EVIDENCE.search(s):
                    warn(rel, i, "thiếu nhãn bằng chứng {verified|inferred|documented-only}")
    if path.name == "00_product_overview.md":
        first = lines[0] if lines else ""
        if not first.startswith("last_synced_commit:"):
            err(rel, 1, "dòng đầu phải là last_synced_commit: <hash>")


def lint_output(path: Path, root: Path, publish: bool, kb_texts: str):
    rel = path.relative_to(root)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not text.startswith("---"):
        err(rel, 1, "thiếu front matter (doc/status/built_from)")
    else:
        fm = text.split("---", 2)[1] if text.count("---") >= 2 else ""
        for key in ("status:", "built_from:", "synced_commit:", "sales_model:", "audience:"):
            if key not in fm:
                err(rel, 1, f"front matter thiếu {key}")
        if publish and re.search(r"status:\s*draft", fm):
            warn(rel, 1, "status vẫn là draft (còn TBD hoặc chưa duyệt?)")
    tbd_count = len(TBD.findall(text))
    fm_text = text.split("---", 2)[1] if text.startswith("---") and text.count("---") >= 2 else ""
    m_ready = re.search(r"readiness:\s*(\S+)", fm_text)
    if not m_ready:
        err(rel, 1, "front matter thiếu readiness: internal-draft | sendable")
    elif tbd_count and m_ready.group(1) == "sendable":
        err(rel, 1, f"readiness: sendable nhưng còn {tbd_count} thẻ [TBD], phải là internal-draft")
    elif tbd_count and m_ready.group(1) == "internal-draft":
        warn(rel, 1, "chưa gửi ngoài được: còn [TBD] (xem danh sách bên dưới)")
    m_rev = re.search(r"reviewed:.*?(4_reviews/\S+\.md)", fm_text)
    if m_rev and not (root / m_rev.group(1)).exists():
        warn(rel, 1, f"reviewed trỏ tới file chưa có: {m_rev.group(1)}")
    m_model = re.search(r"sales_model:\s*(\S+)", fm_text)
    if m_model and m_model.group(1) == "Both" and "(Preview" not in fm_text and "maturity:" not in fm_text:
        warn(rel, 1, "sales_model: Both — xác nhận cả hai mô hình đều released; nếu một mô hình là roadmap, ghi sales_model theo mô hình đã phát hành")
    if "01_business_context.md" in text:
        bc = root / "1_knowledge_base" / "01_business_context.md"
        if bc.exists():
            bct = bc.read_text(encoding="utf-8")
            unconfirmed = len(re.findall(r"status:\s*(suggested|tbd)", bct))
            if unconfirmed:
                warn(rel, 0, f"output trích 01_business_context.md nhưng còn {unconfirmed} mục status suggested/tbd: kiểm tra mục được trích đã confirmed")
    in_code = False
    for i, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
        low = line.lower()
        if REPLACEMENT_CHAR in line:
            err(rel, i, "ký tự lỗi mã hóa U+FFFD (�)")
        if TBD_EMPTY.search(line):
            err(rel, i, "thẻ [TBD] thiếu mô tả: dùng [TBD: cần gì — bộ phận]")
        if path.stem in JARGON_DOCS:
            for j in JARGON:
                if re.search(r"(?<![a-z0-9])" + re.escape(j) + r"(?![a-z0-9])", low):
                    warn(rel, i, f"thuật ngữ kỹ thuật '{j}' trong tài liệu cho lãnh đạo: dịch sang lợi ích hoặc chuyển sang datasheet")
        for rf in re.findall(r"\[ref:\s*([^\]]+)\]", line):
            tgt = rf.strip().split(":")[0].split("#")[0].strip()
            if tgt.startswith("1_knowledge_base") and not (root / tgt).exists():
                err(rel, i, f"[ref] trỏ tới file không tồn tại: {tgt}")
        for w in BANNED:
            if w in low:
                err(rel, i, f"từ cấm '{w}'")
        for w in ABSOLUTES:
            if w in low:
                warn(rel, i, f"từ tuyệt đối '{w}' cần bằng chứng")
        if publish and "[ref:" in line:
            err(rel, i, "còn thẻ [ref:...] trong bản xuất bản")
        for rx, label in SECRET_PATTERNS:
            if rx.search(line):
                err(rel, i, f"{label} trong tài liệu đầu ra")
        if re.search(r"\b(X{2,}|\?{2,})\s?%|\bTODO\b|lorem ipsum", line, re.I):
            err(rel, i, "placeholder chưa được thay (XX%, TODO...)")
        no_tbd = TBD.sub("", line)
        for m in NUMBER_CLAIM.finditer(no_tbd):
            if m.group(0).strip() not in kb_texts:
                warn(rel, i, f"số liệu '{m.group(0).strip()}' không thấy trong kho tri thức, cần kiểm chứng")
    if tbd_count:
        warn(rel, 0, f"còn {tbd_count} thẻ [TBD]")
    m = re.search(r"built_from:\s*\n((?:\s+-\s+.*\n)+)", text)
    if m:
        for item in re.findall(r"-\s+(\S+)", m.group(1)):
            if not (root / item).exists():
                err(rel, 0, f"built_from trỏ tới file không tồn tại: {item}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    root = Path(args[0] if args else ".gtm-docs")
    if not root.is_dir():
        print(f"Không thấy thư mục {root}")
        sys.exit(2)
    kb = root / "1_knowledge_base"
    out = root / "3_outputs"
    kb_files = sorted(kb.rglob("*.md")) if kb.exists() else []
    kb_texts = "\n".join(p.read_text(encoding="utf-8") for p in kb_files)
    if "--strip-refs" in flags:
        for p in sorted(out.glob("*.md")):
            t = p.read_text(encoding="utf-8")
            p.write_text(REF.sub("", t), encoding="utf-8")
            print(f"đã xóa [ref] khỏi {p.name}")
        return
    for p in kb_files:
        lint_kb(p, root)
    for p in sorted(out.glob("*.md")) if out.exists() else []:
        lint_output(p, root, "--publish" in flags, kb_texts)
    for line in warns + errors:
        print(line)
    print(f"\n{len(errors)} lỗi, {len(warns)} cảnh báo")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
