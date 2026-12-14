#!/usr/bin/env python3
"""scan_ai_voice.py — đo dấu hiệu văn bản do máy viết trong tiếng Việt.

Chấm điểm 0-100. Càng thấp càng tốt. Ngưỡng đạt: < 15.

Sáu nhóm dấu hiệu, có trọng số:
    1. Cụm sáo rỗng cấm tuyệt đối (mở bài đà, kết bài rỗng, dẫn dắt giả, filler)
    2. Từ thổi phồng
    3. Tic tương phản "không phải X mà là Y"
    4. Bullet nhãn đậm "**Nhãn**: giải thích"
    5. Dấu câu kiểu máy dịch (— , ; , : trong bullet)
    6. Lặp cấu trúc (mở câu trùng khuôn, nhịp câu đều, liệt kê ba)

Chỉ dùng thư viện chuẩn. Không gọi mạng.

Dùng:
    python3 scripts/scan_ai_voice.py <file> [--json] [--quiet]
"""

import argparse
import json
import re
import sys

# ---------------------------------------------------------------- danh mục

# (regex, nhãn, trọng số mỗi lần xuất hiện, nhóm)
CLICHES = [
    # mở bài đà
    (r"trong\s+bối\s+cảnh\s+(hiện\s+nay|kinh\s+tế\s+hiện\s+nay|toàn\s+cầu\s+hóa|số\s+hóa)", "mở bài đà", 8, "cliche"),
    (r"trong\s+kỷ\s+nguyên\s+(số|4\.0|công\s+nghệ)", "mở bài đà", 8, "cliche"),
    (r"trong\s+thời\s+đại\s+(số|4\.0|công\s+nghệ|hội\s+nhập)", "mở bài đà", 8, "cliche"),
    (r"như\s+chúng\s+ta\s+đã\s+biết", "mở bài đà", 8, "cliche"),
    (r"không\s+thể\s+phủ\s+nhận\s+rằng", "khẳng định rỗng", 8, "cliche"),
    (r"ai\s+cũng\s+biết\s+rằng", "khẳng định rỗng", 8, "cliche"),
    (r"rõ\s+ràng\s+(là|rằng)\b", "khẳng định rỗng", 5, "cliche"),
    (r"có\s+thể\s+thấy\s+rằng", "dẫn dắt giả", 6, "cliche"),
    (r"hãy\s+cùng\s+nhau", "kết bài rỗng", 6, "cliche"),
    (r"cảm\s+ơn\s+(bạn|anh|chị)\s+đã\s+dành\s+thời\s+gian", "kết bài rỗng", 7, "cliche"),
    # kết bài rỗng
    (r"hy\s+vọng\s+(những\s+)?(thông\s+tin|bài\s+viết|nội\s+dung|chia\s+sẻ)\s+(trên\s+)?(sẽ\s+)?(hữu\s+ích|giúp\s+ích|giúp\s+bạn)", "kết bài rỗng", 8, "cliche"),
    (r"hy\s+vọng\s+bài\s+viết", "kết bài rỗng", 8, "cliche"),
    (r"^tóm\s+lại\s*[,:]", "kết bài rỗng", 5, "cliche"),
    # dẫn dắt giả
    (r"nói\s+một\s+cách\s+ngắn\s+gọn", "dẫn dắt giả", 8, "cliche"),
    (r"điều\s+đáng\s+chú\s+ý\s+là", "dẫn dắt giả", 8, "cliche"),
    (r"quan\s+trọng\s+hơn\s+cả", "dẫn dắt giả", 8, "cliche"),
    (r"cần\s+nhấn\s+mạnh\s+rằng", "dẫn dắt giả", 6, "cliche"),
    (r"đáng\s+lưu\s+ý\s+là", "dẫn dắt giả", 6, "cliche"),
    (r"có\s+thể\s+nói\s+rằng", "dẫn dắt giả", 6, "cliche"),
    # filler chatbot
    (r"chắc\s+chắn\s+rồi", "filler chatbot", 8, "cliche"),
    (r"^dưới\s+đây\s+là", "filler chatbot", 8, "cliche"),
    (r"nếu\s+(bạn\s+)?cần\s+thêm\s+(bất\s+kỳ\s+)?(thông\s+tin|chi\s+tiết|hỗ\s+trợ)", "filler chatbot", 8, "cliche"),
    (r"đừng\s+ngần\s+ngại", "filler chatbot", 6, "cliche"),
    (r"hãy\s+cho\s+(tôi|mình)\s+biết\s+nhé", "filler chatbot", 6, "cliche"),
]

HYPE = [
    r"vô\s+cùng\s+(tuyệt\s+vời|ấn\s+tượng|mạnh\s+mẽ|hiệu\s+quả|quan\s+trọng)",
    r"cực\s+kỳ\s+\w+",
    r"tuyệt\s+vời",
    r"hoàn\s+hảo",
    r"đột\s+phá",
    r"bứt\s+phá",
    r"nâng\s+tầm",
    r"chìa\s+khóa\s+(thành\s+công|của\s+sự)",
    r"đáng\s+kinh\s+ngạc",
    r"không\s+giới\s+hạn",
    r"toàn\s+diện\s+và\s+mạnh\s+mẽ",
]

CONTRAST = [
    r"không\s+phải\s+(là\s+)?[^.,;!?\n]{1,60}\s*,?\s*mà\s+(là\s+)?",
    r"không\s+chỉ\s+(là\s+)?[^.,;!?\n]{1,60}\s*mà\s+còn\s+(là\s+)?",
    r"không\s+[^.,;!?\n]{1,40}\s+mà\s+là\s+",
]

FILLER_ADVERBS = [
    r"về\s+cơ\s+bản", r"cơ\s+bản\s+là", r"thực\s+sự\s+là",
    r"thực\s+tế\s+là", r"nhìn\s+chung", r"nói\s+chung\s+là",
]

# từ nối mở câu lặp lại
SENTENCE_STARTERS = [
    "việc ", "điều này ", "điều đó ", "bên cạnh đó", "ngoài ra", "hơn nữa",
    "tuy nhiên", "do đó", "vì vậy", "chúng tôi ", "chúng ta ",
]

HEDGE_NUMBERS = [
    r"khoảng\s+\d", r"gần\s+\d", r"tăng\s+đáng\s+kể", r"giảm\s+đáng\s+kể",
    r"rất\s+nhiều\s+(khách|lợi|chi)", r"một\s+số\s+lớn",
]


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def strip_code(text):
    """Bỏ khối code và inline code — code không phải văn xuôi."""
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", " ", text)
    return text


def normalize(text):
    """Bỏ markdown nhấn mạnh, giữ chữ và dấu câu."""
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", t)
    t = re.sub(r"^\s{0,3}#{1,6}\s+", "", t, flags=re.M)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return t


def count_words(text):
    return len(re.findall(r"[\wÀ-ỹ]+", text, flags=re.UNICODE))


def find_all(patterns, text, label, group):
    hits = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.IGNORECASE | re.MULTILINE):
            hits.append({
                "label": label,
                "match": m.group(0).strip(),
                "start": m.start(),
                "group": group,
            })
    return hits


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def scan(text, raw):
    """Trả về dict kết quả + danh sách phát hiện."""
    body = strip_code(text)
    norm = normalize(body)
    words = max(count_words(norm), 1)
    per_1000 = max(words / 1000.0, 0.05)  # chặn chia nhỏ quá mức
    findings = []

    # 1. sáo rỗng
    for pat, label, weight, group in CLICHES:
        for m in re.finditer(pat, norm, flags=re.IGNORECASE | re.MULTILINE):
            findings.append({
                "code": "CLICHE",
                "group": group,
                "label": label,
                "phrase": m.group(0).strip(),
                "line": line_of(norm, m.start()),
                "weight": weight,
                "note": "cụm cấm tuyệt đối",
            })

    # 2. thổi phồng
    for pat in HYPE:
        for m in re.finditer(pat, norm, flags=re.IGNORECASE):
            findings.append({
                "code": "HYPE",
                "group": "hype",
                "label": "thổi phồng",
                "phrase": m.group(0).strip(),
                "line": line_of(norm, m.start()),
                "weight": 5,
                "note": "tính từ không có số đứng sau",
            })

    # 3. tic tương phản
    contrast_hits = []
    for pat in CONTRAST:
        for m in re.finditer(pat, norm, flags=re.IGNORECASE):
            contrast_hits.append((m.group(0).strip(), line_of(norm, m.start())))
    allowed = max(1, int(per_1000))
    if len(contrast_hits) > allowed:
        excess = len(contrast_hits) - allowed
        for phrase, ln in contrast_hits[allowed:]:
            findings.append({
                "code": "CONTRAST",
                "group": "repetition",
                "label": "tic tương phản",
                "phrase": phrase,
                "line": ln,
                "weight": 6,
                "note": f"vượt ngưỡng {allowed} lần/1.000 từ (tổng {len(contrast_hits)})",
            })
        if excess == 0:
            pass

    # 4. bullet nhãn đậm
    bullets = re.findall(r"^\s{0,3}[-*+]\s+(.+)$", raw, flags=re.M)
    bold_bullets = [b for b in bullets if re.match(r"\*\*[^*]+\*\*\s*[:：]", b)]
    if bullets:
        ratio = len(bold_bullets) / len(bullets)
        if ratio > 0.30:
            penalty = int((ratio - 0.30) * 60)
            findings.append({
                "code": "BOLD_BULLET",
                "group": "repetition",
                "label": "bullet nhãn đậm",
                "phrase": f"{len(bold_bullets)}/{len(bullets)} bullet dạng **Nhãn**: giải thích",
                "line": 0,
                "weight": max(penalty, 5),
                "note": f"tỷ lệ {ratio*100:.0f}%, ngưỡng 30%",
            })

    # 5. dấu câu
    em_dashes = len(re.findall(r"—", norm))
    em_limit = max(2, int(per_1000 * 2))
    if em_dashes > em_limit:
        findings.append({
            "code": "EM_DASH",
            "group": "punctuation",
            "label": "gạch ngang dài",
            "phrase": f"{em_dashes} lần dùng —",
            "line": 0,
            "weight": min((em_dashes - em_limit) * 4, 25),
            "note": f"tối đa {em_limit} lần cho {words} từ",
        })

    colon_bullets = [b for b in bullets if re.search(r"\*\*[^*]+\*\*\s*[:：]", b)]
    if bullets and len(colon_bullets) > max(1, len(bullets) // 5):
        findings.append({
            "code": "COLON_BULLET",
            "group": "punctuation",
            "label": "hai chấm trong bullet",
            "phrase": f"{len(colon_bullets)} bullet dùng khuôn Nhãn: giải thích",
            "line": 0,
            "weight": 6,
            "note": "khuôn biểu mẫu, không phải văn",
        })

    # 6a. trạng từ đệm
    for pat in FILLER_ADVERBS:
        for m in re.finditer(pat, norm, flags=re.IGNORECASE):
            findings.append({
                "code": "ADVERB",
                "group": "repetition",
                "label": "trạng từ đệm",
                "phrase": m.group(0).strip(),
                "line": line_of(norm, m.start()),
                "weight": 4,
                "note": "xoá đi nghĩa không đổi",
            })

    # 6b. mở câu trùng khuôn
    sentences = re.split(r"[.!?]\s+|\n{2,}", norm)
    sentences = [s.strip() for s in sentences if s.strip()]
    starter_counts = {}
    for s in sentences:
        low = s.lower()
        for st in SENTENCE_STARTERS:
            if low.startswith(st):
                starter_counts[st] = starter_counts.get(st, 0) + 1
    for st, c in starter_counts.items():
        if c > 2:
            findings.append({
                "code": "REPEAT_STARTER",
                "group": "repetition",
                "label": "mở câu trùng khuôn",
                "phrase": f'"{st.strip()}" × {c}',
                "line": 0,
                "weight": min((c - 2) * 5, 18),
                "note": "ngưỡng 2 lần/bài",
            })

    # 6c. nhịp câu đều
    lengths = [count_words(s) for s in sentences]
    if len(lengths) >= 6:
        mean = sum(lengths) / len(lengths)
        var = sum((l - mean) ** 2 for l in lengths) / len(lengths)
        std = var ** 0.5
        cv = std / mean if mean else 0
        if cv < 0.28:
            findings.append({
                "code": "FLAT_RHYTHM",
                "group": "repetition",
                "label": "nhịp câu đều",
                "phrase": f"độ lệch chuẩn {std:.1f} từ / trung bình {mean:.1f} từ (CV {cv:.2f})",
                "line": 0,
                "weight": 14,
                "note": "câu dài ngắn không đổi theo trọng lượng thông tin",
            })

    # 6d. số mờ
    for pat in HEDGE_NUMBERS:
        for m in re.finditer(pat, norm, flags=re.IGNORECASE):
            findings.append({
                "code": "HEDGE_NUMBER",
                "group": "fact",
                "label": "số mờ",
                "phrase": m.group(0).strip(),
                "line": line_of(norm, m.start()),
                "weight": 5,
                "note": "tạo cảm giác có dữ liệu mà không có dữ liệu",
            })

    # ---- tính điểm: bão hoà theo nhóm, để một lỗi lặp không đẩy điểm vô lý
    group_caps = {
        "cliche": 55,
        "hype": 25,
        "repetition": 30,
        "punctuation": 20,
        "fact": 20,
    }
    raw_by_group = {}
    for f in findings:
        raw_by_group[f["group"]] = raw_by_group.get(f["group"], 0) + f["weight"]

    score = 0.0
    breakdown = {}
    for g, cap in group_caps.items():
        v = raw_by_group.get(g, 0)
        # bão hoà mềm: vượt cap thì vẫn cộng thêm nhưng chậm dần
        if v <= cap:
            contribution = v
        else:
            contribution = cap + (v - cap) * 0.25
        breakdown[g] = round(contribution, 1)
        score += contribution

    score = min(round(score, 1), 100.0)

    counts = {}
    for f in findings:
        counts[f["code"]] = counts.get(f["code"], 0) + 1

    return {
        "score": score,
        "words": words,
        "sentences": len(sentences),
        "findings": findings,
        "breakdown": breakdown,
        "counts": counts,
        "passed": score < 15,
    }


def render(path, result, quiet=False):
    out = []
    if not quiet:
        out.append(f"File: {path}")
        out.append(f"Từ: {result['words']} · Câu: {result['sentences']}")
        out.append("")

    score = result["score"]
    verdict = "ĐẠT" if result["passed"] else "CHƯA ĐẠT"
    bar_len = 30
    filled = int(score / 100 * bar_len)
    bar = "#" * filled + "." * (bar_len - filled)

    out.append(f"Điểm AI: {score:.1f}/100  [{bar}]  {verdict}  (ngưỡng < 15)")
    out.append("")

    if result["findings"]:
        out.append("Phân bố điểm theo nhóm:")
        for g, v in result["breakdown"].items():
            if v:
                out.append(f"  {g:<12} {v:>5.1f}")
        out.append("")
        out.append("Phát hiện:")
        for f in sorted(result["findings"], key=lambda x: (x["line"] or 0, x["code"])):
            loc = f"dòng {f['line']}" if f["line"] else "toàn bài"
            out.append(f"  [{f['code']:<14}] {loc:<10} \"{f['phrase']}\"  ({f['note']})")
    else:
        out.append("Không phát hiện dấu hiệu nào trong 6 nhóm.")

    if not result["passed"]:
        out.append("")
        out.append("Gợi ý: xem references/02-anti-ai-patterns.md, mục tương ứng từng mã lỗi.")

    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(
        description="Chấm điểm dấu hiệu văn bản AI cho tiếng Việt (0-100, đạt khi < 15)."
    )
    ap.add_argument("file", help="tệp .md hoặc .txt cần quét")
    ap.add_argument("--json", action="store_true", help="xuất JSON")
    ap.add_argument("--quiet", action="store_true", help="chỉ in điểm và phát hiện")
    ap.add_argument("--fail-under", type=float, default=15.0,
                    help="ngưỡng đạt (mặc định 15); trả mã lỗi 1 nếu không đạt")
    args = ap.parse_args()

    try:
        text = read_text(args.file)
    except OSError as e:
        print(f"Lỗi đọc tệp: {e}", file=sys.stderr)
        return 2

    result = scan(text, text)

    if args.json:
        print(json.dumps({
            "file": args.file,
            "score": result["score"],
            "passed": result["score"] < args.fail_under,
            "words": result["words"],
            "counts": result["counts"],
            "breakdown": result["breakdown"],
            "findings": result["findings"],
        }, ensure_ascii=False, indent=2))
    else:
        print(render(args.file, result, quiet=args.quiet))
        if len(sys.argv) > 1 and sys.argv[1] == "--json":
            pass

    return 0 if result["score"] < args.fail_under else 1


if __name__ == "__main__":
    sys.exit(main())
