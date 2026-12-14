#!/usr/bin/env python3
"""verify_facts.py — đối chiếu dữ kiện giữa bản gốc và bản đã viết lại.

Trích bốn nhóm dữ kiện từ cả hai tệp rồi so:
    1. Số và phần trăm      (1,8% · 180.000 · 37)
    2. Mốc thời gian        (12/03 · quý 1/2026 · 15/05 · tháng 6/2026)
    3. Tên riêng, viết tắt  (VNP · SLA · API · CTO)
    4. Từ phủ định, giới hạn (chưa · không · chỉ · tối đa · ngoại trừ ...)

Kết quả: PASS nếu không mất dữ kiện và không tự thêm số.

Ba loại lỗi:
    MISSING      dữ kiện có trong nguồn, mất trong bản viết
    INVENTED     dữ kiện có trong bản viết, không có trong nguồn
    LOST_NEGATION số lần dùng từ phủ định bị giảm

Chỉ dùng thư viện chuẩn. Không gọi mạng.

Dùng:
    python3 scripts/verify_facts.py <nguồn> <bản-viết> [--json] [--strict]
"""

import argparse
import json
import re
import sys

# ------------------------------------------------------------ trích số

NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*")
PERCENT_RE = re.compile(r"\d+(?:[.,]\d+)*\s*%")

# Từ phủ định / giới hạn chia hai mức.
#
# HARD — đổi phạm vi hoặc giới hạn của một dữ kiện. Mất là lỗi thật.
# SOFT — mang sắc thái nhấn mạnh. Văn bản chặt hơn có thể bỏ mà không đổi dữ kiện,
#        nên chỉ cảnh báo, trừ khi chạy --strict.
NEGATIONS_HARD = [
    "chưa bao giờ", "không bao gồm", "tuyệt đối không", "không hề",
    "ngoại trừ", "không quá", "không một",
    "chưa", "trừ",
    "duy nhất", "tối đa", "tối thiểu", "ít nhất",
]
NEGATIONS_SOFT = [
    "không", "chẳng", "chớ", "chỉ",
]
NEGATIONS = NEGATIONS_HARD + NEGATIONS_SOFT


def norm_number(token):
    """Chuẩn hoá số Việt/Anh về cùng một giá trị.

    180.000 -> 180000 ; 2.400 -> 2400 ; 1,8 -> 1.8 ; 1.8 -> 1.8
    """
    t = token.strip().replace(" ", "")
    parts = re.split(r"[.,]", t)
    if len(parts) == 1:
        return parts[0]
    # toàn bộ nhóm sau dấu đều đúng 3 chữ số -> phân cách nghìn
    if all(len(p) == 3 for p in parts[1:]):
        return "".join(parts)
    return "".join(parts[:-1]) + "." + parts[-1]


# ------------------------------------------------------------ trích ngày

DATE_PATTERNS = [
    # 12/03/2026, 12-03-2026
    (re.compile(r"\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b"), "dmy"),
    # quý 1/2026, quý 4 năm 2025, q1 2026
    (re.compile(r"\bquý\s*(\d)\s*(?:/|năm\s*|-\s*)?\s*(\d{4})?", re.IGNORECASE), "quarter"),
    # tháng 6/2026, tháng 6 năm 2026
    (re.compile(r"\btháng\s*(\d{1,2})\s*(?:/|năm\s*)?\s*(\d{4})?", re.IGNORECASE), "month"),
    # tuần 24
    (re.compile(r"\btuần\s*(\d{1,2})\b", re.IGNORECASE), "week"),
    # 12/03, 15-05
    (re.compile(r"\b(\d{1,2})[/-](\d{1,2})\b(?![/-]\d)"), "dm"),
    # 6/2026 (tháng/năm)
    (re.compile(r"\b(\d{1,2})/(\d{4})\b"), "my"),
    # năm 2026
    (re.compile(r"\bnăm\s*(\d{4})\b", re.IGNORECASE), "year"),
]


def extract_dates(text):
    """Trả (set khoá ngày, text đã che các ngày)."""
    found = set()
    masked = text

    for rx, kind in DATE_PATTERNS:
        for m in list(rx.finditer(masked)):
            g = m.groups()
            key = None
            if kind == "dmy":
                key = f"{int(g[0]):02d}/{int(g[1]):02d}/{g[2]}"
            elif kind == "quarter":
                year = g[1] or "?"
                key = f"Q{int(g[0])}/{year}"
            elif kind == "month":
                year = g[1] or "?"
                key = f"M{int(g[0]):02d}/{year}"
            elif kind == "week":
                key = f"W{int(g[0]):02d}"
            elif kind == "dm":
                a, b = int(g[0]), int(g[1])
                if a > 31 or b > 31:
                    continue
                key = f"{a:02d}/{b:02d}"
            elif kind == "my":
                key = f"M{int(g[0]):02d}/{g[1]}"
            elif kind == "year":
                key = f"Y{g[0]}"

            if key is None:
                continue
            found.add(key)
            masked = masked[:m.start()] + (" " * len(m.group(0))) + masked[m.end():]
    return found, masked


def extract_numbers(text):
    """Trả dict {giá_trị: {'percent': bool, 'raw': [chuỗi gốc]}}."""
    result = {}
    for m in PERCENT_RE.finditer(text):
        tok = re.match(r"\d+(?:[.,]\d+)*", m.group(0)).group(0)
        v = norm_number(tok)
        d = result.setdefault(v, {"percent": True, "raw": []})
        d["percent"] = True
        d["raw"].append(m.group(0).strip())

    # che phần trăm để không đếm hai lần
    plain = PERCENT_RE.sub(" ", text)
    for m in NUMBER_RE.finditer(plain):
        v = norm_number(m.group(0))
        d = result.setdefault(v, {"percent": False, "raw": []})
        d["raw"].append(m.group(0))
    return result


ACRONYM_RE = re.compile(r"\b[A-Z][A-Z0-9]{1,5}\b")
# tên riêng tiếng Việt: 2+ âm tiết viết hoa liền nhau
VI_NAME_RE = re.compile(
    r"\b(?:[A-ZĐÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴ]"
    r"[a-zàáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]+)"
    r"(?:\s+(?:[A-ZĐÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴ]"
    r"[a-zàáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]+)){1,3}"
)

# từ viết hoa phổ biến, không phải tên riêng
COMMON_CAPS = {
    "tôi", "chúng", "anh", "chị", "em", "bạn", "họ", "nó", "mình",
    "theo", "với", "trong", "ngoài", "nếu", "khi", "vì", "do", "để",
    "ngày", "tháng", "quý", "tuần", "năm", "giờ", "phút", "lần",
    "đề", "nghị", "kết", "luận", "lý", "do", "mục", "tiêu", "phần",
    "báo", "cáo", "kế", "hoạch", "giải", "pháp", "vấn", "điểm",
    "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín", "mười",
    "trước", "sau", "trên", "dưới", "và", "hoặc", "nhưng", "còn",
    "vậy", "đó", "này", "ấy", "tại", "về", "từ", "đến", "của",
}


def extract_proper_nouns(text):
    found = set()
    for m in ACRONYM_RE.finditer(text):
        tok = m.group(0)
        if tok.isupper() and len(tok) >= 2:
            found.add(tok)
    for m in VI_NAME_RE.finditer(text):
        phrase = m.group(0).strip()
        words = phrase.split()
        if words[0].lower() in COMMON_CAPS:
            continue
        if len(words) >= 2:
            found.add(phrase)
    return found


def extract_negations(text):
    low = text.lower()
    counts = {}
    for w in NEGATIONS:
        c = len(re.findall(r"\b" + re.escape(w) + r"\b", low))
        if c:
            counts[w] = c
    return counts


# ------------------------------------------------------------ so sánh


def compare(source_path, output_path):
    src = open(source_path, encoding="utf-8").read()
    out = open(output_path, encoding="utf-8").read()

    issues = []

    # --- ngày
    src_dates, src_masked = extract_dates(src)
    out_dates, out_masked = extract_dates(out)
    for d in sorted(src_dates - out_dates):
        issues.append({"type": "MISSING", "class": "date", "value": d,
                       "note": "mốc thời gian có trong nguồn, không có trong bản viết"})
    for d in sorted(out_dates - src_dates):
        issues.append({"type": "INVENTED", "class": "date", "value": d,
                       "note": "mốc thời gian không có trong nguồn"})

    # --- số
    src_nums = extract_numbers(src_masked)
    out_nums = extract_numbers(out_masked)
    for v, meta in sorted(src_nums.items(), key=lambda kv: -len(kv[0])):
        if v not in out_nums:
            issues.append({
                "type": "MISSING", "class": "number",
                "value": f"{meta['raw'][0]}{'%' if meta['percent'] else ''}",
                "note": "số liệu có trong nguồn, không có trong bản viết",
            })
    for v, meta in sorted(out_nums.items(), key=lambda kv: -len(kv[0])):
        if v not in src_nums:
            issues.append({
                "type": "INVENTED", "class": "number",
                "value": f"{meta['raw'][0]}{'%' if meta['percent'] else ''}",
                "note": "số liệu không có trong nguồn — số do máy tạo",
            })

    # --- tên riêng
    src_pn = extract_proper_nouns(src)
    out_pn = extract_proper_nouns(out)
    for p in sorted(src_pn - out_pn):
        issues.append({"type": "MISSING", "class": "proper_noun", "value": p,
                       "note": "tên riêng có trong nguồn, không có trong bản viết"})

    # --- phủ định và giới hạn
    src_neg = extract_negations(src)
    out_neg = extract_negations(out)
    warnings = []
    for w, c in src_neg.items():
        oc = out_neg.get(w, 0)
        if oc >= c:
            continue
        item = {
            "class": "negation", "value": w,
            "note": f"nguồn {c} lần, bản viết {oc} lần",
        }
        if w in NEGATIONS_SOFT:
            warnings.append(dict(item, type="SOFT_NEGATION",
                                 note=item["note"] + " — sắc thái nhấn mạnh, không đổi dữ kiện"))
        else:
            issues.append(dict(item, type="LOST_NEGATION",
                               note=item["note"] + " — từ giới hạn, đổi phạm vi dữ kiện"))

    return {
        "source": source_path,
        "output": output_path,
        "issues": issues,
        "warnings": warnings,
        "stats": {
            "dates": (len(src_dates), len(out_dates)),
            "numbers": (len(src_nums), len(out_nums)),
            "proper_nouns": (len(src_pn), len(out_pn)),
            "negations": (sum(src_neg.values()), sum(out_neg.values())),
        },
        "passed": not issues,
    }


def render(result):
    lines = []
    lines.append(f"Nguồn     : {result['source']}")
    lines.append(f"Bản viết  : {result['output']}")
    lines.append("")
    s = result["stats"]
    lines.append(f"Trích xuất  ngày {s['dates'][0]}/{s['dates'][1]} · "
                 f"số {s['numbers'][0]}/{s['numbers'][1]} · "
                 f"tên riêng {s['proper_nouns'][0]}/{s['proper_nouns'][1]} · "
                 f"phủ định {s['negations'][0]}/{s['negations'][1]}")
    lines.append("")

    if result["passed"]:
        lines.append("KẾT QUẢ: PASS — không mất dữ kiện, không thêm số.")
        if result.get("warnings"):
            lines.append("")
            lines.append("Cảnh báo (không chặn):")
            for w in result["warnings"]:
                lines.append(f"  [{w['type']:<14}] {w['value']:<24} {w['note']}")
        return "\n".join(lines)

    lines.append(f"KẾT QUẢ: MISMATCH — {len(result['issues'])} vấn đề")
    lines.append("")
    order = {"INVENTED": 0, "LOST_NEGATION": 1, "MISSING": 2}
    for it in sorted(result["issues"], key=lambda x: order.get(x["type"], 9)):
        lines.append(f"  [{it['type']:<14}] {it['value']:<24} {it['note']}")
    if result.get("warnings"):
        lines.append("")
        lines.append("Cảnh báo (không chặn):")
        for w in result["warnings"]:
            lines.append(f"  [{w['type']:<14}] {w['value']:<24} {w['note']}")
    lines.append("")
    lines.append("Sửa theo thứ tự: INVENTED (số không có nguồn) → LOST_NEGATION (mất từ giới hạn) → MISSING.")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Đối chiếu số, ngày, tên riêng, phủ định giữa nguồn và bản viết."
    )
    ap.add_argument("source", help="tệp ghi chú gốc")
    ap.add_argument("output", help="tệp đã viết lại")
    ap.add_argument("--json", action="store_true", help="xuất JSON")
    ap.add_argument("--strict", action="store_true",
                    help="coi cảnh báo về từ nhấn mạnh (không, chẳng, chỉ) là lỗi")
    args = ap.parse_args()

    try:
        result = compare(args.source, args.output)
    except OSError as e:
        print(f"Lỗi đọc tệp: {e}", file=sys.stderr)
        return 2

    ok = result["passed"] and not (args.strict and result.get("warnings"))

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render(result))

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
