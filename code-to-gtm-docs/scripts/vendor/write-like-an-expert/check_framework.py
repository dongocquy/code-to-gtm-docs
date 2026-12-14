#!/usr/bin/env python3
"""check_framework.py — kiểm bản viết có đi đúng luồng khung lập luận không.

Chấm 0-100. Ngưỡng đạt: >= 75.

Bảy khung:
    PREP    Kết luận · Lý do · Bằng chứng · Chốt hành động
    PAS     Vấn đề · Hệ quả không hành động · Giải pháp
    SCQA    Bối cảnh · Nút thắt · Câu hỏi · Câu trả lời
    WSW     What · So What · Now What
    STAR    Situation · Task · Action · Result
    BAB     Before · After · Bridge
    SLA     Story · Lesson · Application

Mỗi khung là một checklist có trọng số. Script không đọc hiểu nghĩa — nó kiểm
dấu hiệu cấu trúc mà người đọc cũng dùng để cảm nhận: câu đầu có phải kết luận,
giữa bài có số không, cuối bài có việc cần làm không.

Chỉ dùng thư viện chuẩn. Không gọi mạng.

Dùng:
    python3 scripts/check_framework.py <file> --framework PREP [--json]
    python3 scripts/check_framework.py --list
"""

import argparse
import json
import re
import sys

# --------------------------------------------------------------- tiện ích

LABEL_PATTERNS = [
    r"\[\s*(kết\s+luận|lý\s+do|bằng\s+chứng|vấn\s+đề|giải\s+pháp|bối\s+cảnh|kết\s+quả|hành\s+động|mục\s+tiêu)\s*\]\s*:",
    r"\*\*\s*(point|reason|example|problem|agitate|solution|situation|complication|question|answer|task|action|result|before|after|bridge|story|lesson|application)\s*:?\s*\*\*",
    r"\(\s*(point|reason|example|problem|solution|situation|task|action|result|before|after|bridge)\s*\)",
]

CONTEXT_OPENERS = [
    "trong bối cảnh", "trong kỷ nguyên", "trong thời đại", "như chúng ta đã biết",
    "như đã đề cập", "thời gian qua", "thời gian vừa qua", "hiện nay",
    "ngày nay", "trước khi đi vào", "bài viết này",
]

CLAIM_VERBS = [
    "nên", "dừng", "chọn", "đề nghị", "đề xuất", "cần", "phải", "hoãn", "giữ",
    "tăng", "giảm", "cắt", "gộp", "tách", "chuyển", "thay", "bỏ", "thêm",
    "không nên", "quyết định", "phê duyệt", "chốt", "ưu tiên", "dồn",
]

ACTION_VERBS = [
    "đề nghị", "chốt", "phê duyệt", "gửi", "triển khai", "bắt đầu", "dừng",
    "dồn", "rà soát", "kiểm", "báo cáo", "chỉ đạo", "giao", "làm", "thử",
    "xuống còn", "huy động", "chốt lại", "thực hiện", "áp dụng",
    "bổ sung", "theo dõi", "sửa", "tách", "gộp", "tăng cường", "đo",
    "lên lịch", "kiểm tra", "cắt", "thay", "xử lý", "mở rộng", "dừng lại",
]

REASON_MARKERS = [
    "vì", "do ", "lý do", "nguyên nhân", "bởi", "xuất phát từ", "căn cứ",
]

IMPACT_MARKERS = [
    "chi phí", "doanh thu", "rủi ro", "tỷ đồng", "triệu đồng", "biên lợi nhuận",
    "mất", "ảnh hưởng", "tác động", "thiệt hại", "cơ hội", "chậm", "giờ",
    "nhân sự", "ngân sách", "nếu giữ nguyên", "nếu không",
]

SOLUTION_MARKERS = [
    "giải pháp", "phương án", "cách", "hướng", "tách", "bổ sung", "triển khai",
    "đề xuất", "xây", "thay", "dùng lại", "giai đoạn", "lộ trình",
]

QUESTION_MARKERS = [
    "làm sao", "làm thế nào", "vì sao", "tại sao", "bằng cách nào",
    "câu hỏi", "vậy ", "liệu ",
]

COMPLICATION_MARKERS = [
    "từ tháng", "từ quý", "tuy nhiên", "nhưng", "trong khi đó", "đến tháng",
    "bắt đầu từ", "sự cố", "vượt", "đột ngột", "bất ngờ", "mới xuất hiện",
]

GOAL_MARKERS = [
    "mục tiêu", "đặt ra", "cần đạt", "ngưỡng", "cam kết", "phải giữ",
    "phải đưa", "yêu cầu",
]

BEFORE_MARKERS = [
    "hiện tại", "hiện nay", "đang", "mỗi lần", "trước đây", "trước khi đổi",
    "thường", "phải chờ", "mất", "vướng",
]

AFTER_MARKERS = [
    "sau khi", "sau đó", "sẽ", "xuống còn", "từ", "trở thành", "không còn",
    "tự ", "thay vì",
]

BRIDGE_MARKERS = [
    "bước", "đầu tiên", "tuần này", "tháng này", "bắt đầu bằng", "cách làm",
    "dùng", "áp dụng", "lộ trình", "gồm hai việc", "gồm ba việc",
]

LESSON_MARKERS = [
    "tôi học được", "mình học được", "bài học", "nguyên tắc", "tôi nhận ra",
    "hóa ra", "điều tôi hiểu", "kết luận rút ra",
]

APPLY_MARKERS = [
    "nếu bạn", "bạn có thể", "thử", "hãy", "việc cần làm", "áp dụng ngay",
    "tuần này", "bước tiếp theo",
]

DATE_RE = re.compile(
    r"\b\d{1,2}[/-]\d{1,2}(?:[/-]\d{4})?\b|\bquý\s*\d|\btháng\s*\d+|\btuần\s*\d+|"
    r"\b\d{4}\b|\bmốc\b|\bhạn\b|\bdeadline\b|\btrước\s+thứ\b|\bthứ\s+(hai|ba|tư|năm|sáu|bảy)\b",
    re.IGNORECASE,
)
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*\s*%?")


def blocks(text):
    """Tách đoạn: bỏ tiêu đề markdown và dòng trống."""
    out = []
    for part in re.split(r"\n\s*\n", text):
        p = part.strip()
        if not p:
            continue
        if re.match(r"^#{1,6}\s+", p) and len(p.split("\n")) == 1:
            continue
        p = re.sub(r"^#{1,6}\s+", "", p, flags=re.M)
        out.append(p)
    return out


def sentences(text):
    # Bỏ hẳn dòng tiêu đề markdown: tiêu đề không phải câu, giữ lại sẽ khiến
    # tiêu chí "câu 1 là kết luận" luôn đạt một cách vô nghĩa.
    t = re.sub(r"^[ \t]*#{1,6}[ \t].*$", "", text, flags=re.M)
    t = re.sub(r"^[ \t]*[-*+][ \t]+", "", t, flags=re.M)
    parts = re.split(r"(?<=[.!?])\s+|\n+", t)
    return [s.strip() for s in parts if s.strip()]


def has_any(text, words):
    low = text.lower()
    return any(w in low for w in words)


def count_numbers(text):
    return len(NUMBER_RE.findall(text))


def labels_leaked(text):
    for pat in LABEL_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            return m.group(0).strip()
    return None


class Checker:
    def __init__(self, text_normalized, text_raw):
        self.text = text_normalized
        self.raw = text_raw
        self.paras = blocks(text_normalized)
        self.sents = sentences(text_normalized)
        self.checks = []

    def add(self, name, weight, ok, detail):
        self.checks.append({
            "name": name, "weight": weight,
            "passed": bool(ok), "detail": detail,
        })

    def score(self):
        total = sum(c["weight"] for c in self.checks) or 1
        got = sum(c["weight"] for c in self.checks if c["passed"])
        return round(got / total * 100, 1)

    def first(self):
        return self.sents[0] if self.sents else ""

    def last_para(self):
        return self.paras[-1] if self.paras else ""

    def body(self):
        return "\n".join(self.paras[1:-1]) if len(self.paras) > 2 else self.text


# --------------------------------------------------------------- các khung


def check_prep(c):
    first = c.first()
    words = len(first.split())
    opens_context = any(first.lower().startswith(p) for p in CONTEXT_OPENERS)
    is_question = first.rstrip().endswith("?")
    assertive = (not is_question) and (not opens_context) and 6 <= words <= 70
    c.add("Câu 1 là kết luận khẳng định", 20, assertive,
          f'"{first[:70]}..." ({words} từ)' + (" — mở bằng bối cảnh" if opens_context else ""))

    c.add("Câu 1 có động từ hành động/chọn lựa", 15, has_any(first, CLAIM_VERBS),
          "tìm thấy động từ kết luận" if has_any(first, CLAIM_VERBS) else "câu 1 chỉ nêu trạng thái")

    body = c.body() or c.text
    n = count_numbers(body)
    c.add("Phần giữa có bằng chứng số", 15, n >= 1, f"{n} số liệu")
    c.add("Bằng chứng đủ dày (>= 2 số liệu)", 10, n >= 2, f"{n} số liệu")

    c.add("Có phần lý do tách khỏi bằng chứng", 10, has_any(body, REASON_MARKERS),
          "có từ nối lý do" if has_any(body, REASON_MARKERS) else "thiếu phần lý do")

    last = c.last_para()
    act = has_any(last, ACTION_VERBS)
    due = bool(DATE_RE.search(last))
    c.add("Chốt có việc cần làm", 15, act,
          "có động từ hành động" if act else "kết bài không có việc cần làm")
    c.add("Chốt có mốc hoặc người chịu trách nhiệm", 10, due,
          "có mốc thời gian" if due else "thiếu mốc")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


def check_pas(c):
    first_para = c.paras[0] if c.paras else ""
    n_problem = count_numbers(first_para)
    concrete = n_problem >= 1 or has_any(first_para, ["giờ", "lần", "tháng", "ngày", "%"])
    c.add("Vấn đề nêu cụ thể, đo được", 20, concrete,
          f"{n_problem} số liệu trong đoạn vấn đề")

    # PAS mở bằng TRẠNG THÁI vấn đề. Mở bằng quyết định/đề nghị là dấu hiệu
    # của PREP, không phải PAS — nếu không chặn, mọi bài PREP sẽ đội lốt PAS.
    opens_with_decision = has_any(c.first(), CLAIM_VERBS) and not has_any(
        c.first(), ["đang", "hiện", "mỗi ngày", "mỗi tháng", "còn", "vẫn"]
    )
    c.add("Mở bằng trạng thái vấn đề, không phải kết luận", 5, not opens_with_decision,
          "câu 1 nêu trạng thái" if not opens_with_decision
          else "câu 1 đã chốt phương án — đây là dấu hiệu của PREP")

    impact = has_any(c.text, IMPACT_MARKERS)
    money = bool(re.search(r"(tỷ|triệu|nghìn)\s*đồng|giờ|nhân sự|%", c.text))
    c.add("Có hệ quả nếu không làm", 20, impact, "có từ chỉ hệ quả" if impact else "thiếu hệ quả")
    c.add("Hệ quả quy được ra tiền/thời gian", 15, impact and money,
          "có đơn vị đo" if money else "hệ quả chỉ mang tính cảm xúc")

    sol = has_any(c.text, SOLUTION_MARKERS)
    c.add("Có giải pháp trúng vấn đề", 20, sol, "có từ chỉ giải pháp" if sol else "thiếu giải pháp")
    c.add("Giải pháp có phạm vi thời gian", 15, bool(DATE_RE.search(c.text)),
          "có mốc" if DATE_RE.search(c.text) else "giải pháp không có mốc")

    # Agitate là phần phân biệt PAS với một báo cáo trạng thái (WSW).
    # Báo cáo nêu số rồi nêu việc; PAS phải nói rõ cái giá của việc KHÔNG làm.
    cost_of_inaction = has_any(c.text, [
        "nếu không", "nếu giữ", "nếu để", "để nguyên", "kéo dài", "sẽ tăng",
        "sẽ mất", "nguy cơ", "đến quý", "mỗi ngày", "mỗi tháng", "đang phải",
    ])
    c.add("Agitate: nêu cái giá của việc không làm", 20, cost_of_inaction,
          "có cái giá của việc không làm" if cost_of_inaction
          else "chỉ mô tả hiện trạng — đây là báo cáo (WSW), không phải PAS")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


def check_scqa(c):
    first = c.paras[0] if c.paras else ""
    baseline = not has_any(first, ["yếu", "kém", "tệ", "thảm họa"])
    c.add("Bối cảnh không chứa đánh giá", 15, baseline,
          "đoạn mở nêu thực tế" if baseline else "đoạn mở đã đánh giá")

    comp = has_any(c.text, COMPLICATION_MARKERS) and bool(DATE_RE.search(c.text))
    c.add("Nút thắt có biến cố và mốc", 25, comp,
          "có biến cố kèm mốc" if comp else "thiếu biến cố hoặc mốc")

    q = c.text.count("?") >= 1 or has_any(c.text, QUESTION_MARKERS)
    c.add("Có câu hỏi trọng tâm", 25, q,
          "có câu hỏi" if q else "nhảy thẳng từ nút thắt sang giải pháp")

    ans = has_any(c.text, SOLUTION_MARKERS)
    c.add("Có câu trả lời chiến lược", 25, ans, "có hướng trả lời" if ans else "thiếu câu trả lời")

    one_dir = len(re.findall(r"phương án\s*\d|hướng\s*\d", c.text, re.IGNORECASE)) <= 1
    c.add("Chỉ một hướng chính", 10, one_dir, "một hướng" if one_dir else "liệt kê nhiều phương án")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


def split_three(c):
    """Chia văn bản thành ba phần (đầu / giữa / cuối) để chấm các khung.

    Ưu tiên chia theo đoạn. Nhưng người viết hay trình bày liền một đoạn, và
    khi đó cách chia theo đoạn cho ra phần giữa rỗng — khiến tiêu chí "So What"
    trượt oan dù bài hoàn toàn đúng. Vì vậy: một đoạn thì chia theo câu.
    """
    paras = [p for p in c.paras if p.strip()]
    if len(paras) >= 3:
        return paras[0], "\n".join(paras[1:-1]), paras[-1]
    if len(paras) == 2:
        return paras[0], paras[1], paras[1]

    sents = c.sents
    if len(sents) >= 3:
        return sents[0], " ".join(sents[1:-1]), sents[-1]
    if len(sents) == 2:
        return sents[0], sents[1], sents[1]
    return c.text, c.text, c.text


def check_wsw(c):
    head, mid, last = split_three(c)
    facts = count_numbers(head) >= 1 or has_any(head, ["%", "tăng", "giảm", "so với"])
    c.add("Phần What có dữ kiện khách quan", 25, facts,
          f"{count_numbers(head)} số liệu ở phần What")

    impact = has_any(mid, IMPACT_MARKERS)
    c.add("Phần So What nêu tác động kinh doanh", 25, impact,
          "có từ chỉ tác động" if impact else "So What chỉ nhắc lại What")

    act = has_any(last, ACTION_VERBS)
    owner = bool(re.search(r"đội|phòng|ban|anh|chị|nhóm|bộ phận|chủ trì", last, re.IGNORECASE))
    due = bool(DATE_RE.search(last))
    c.add("Phần Now What có việc làm ngay", 20, act, "có động từ hành động" if act else "thiếu việc làm")
    c.add("Now What có người và hạn", 20, owner and due,
          f"người={owner}, hạn={due}")

    c.add("What không trộn nhận định", 5, not has_any(head, ["đáng lo", "tệ", "thảm họa"]),
          "phần What giữ khách quan" if not has_any(head, ["đáng lo", "tệ", "thảm họa"])
          else "phần What đã chèn nhận định")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


def check_star(c):
    first = c.paras[0] if c.paras else ""
    ctx = bool(DATE_RE.search(first))
    c.add("Situation có mốc", 15, ctx, "có mốc" if ctx else "bối cảnh không có mốc")

    goal = has_any(c.text, GOAL_MARKERS) and count_numbers(c.text) >= 2
    c.add("Task có mục tiêu đo được", 20, goal,
          "có mục tiêu kèm số" if goal else "mục tiêu không có ngưỡng")

    act = has_any(c.text, ACTION_VERBS)
    subject = bool(re.search(r"đội|tôi|chúng tôi|nhóm|phòng|ban", c.text, re.IGNORECASE))
    c.add("Action nêu việc đã làm", 20, act, "có chuỗi hành động" if act else "thiếu phần hành động")
    c.add("Action có chủ thể", 10, subject, "có chủ thể" if subject else "bị động, giấu ai làm")

    last = c.last_para()
    nums_last = count_numbers(last)
    compare = bool(re.search(r"từ|so với|xuống|tăng|lên|đạt|giữ", last, re.IGNORECASE))
    c.add("Result có số", 20, nums_last >= 1, f"{nums_last} số liệu ở kết quả")
    c.add("Result có mốc so sánh", 10, compare, "có trước/sau" if compare else "chỉ nêu số tuyệt đối")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


def check_bab(c):
    first = c.paras[0] if c.paras else ""
    before = has_any(first, BEFORE_MARKERS)
    detail = count_numbers(first) >= 1 or has_any(first, ["mỗi lần", "trung bình", "thường"])
    c.add("Before là cảnh quen thuộc", 25, before, "có dấu hiệu hiện trạng" if before else "chưa mở bằng hiện trạng")
    c.add("Before có chi tiết cụ thể", 15, detail, "có chi tiết/số" if detail else "chung chung")

    after = has_any(c.text, AFTER_MARKERS)
    measurable = count_numbers(c.text) >= 2
    c.add("After mô tả trạng thái đích", 20, after, "có dấu hiệu trạng thái sau" if after else "thiếu After")
    c.add("After có số hoặc trạng thái đo được", 10, measurable, "có số" if measurable else "After là khẩu hiệu")

    last = c.last_para()
    bridge = has_any(last, BRIDGE_MARKERS)
    soon = bool(re.search(r"tuần này|7 ngày|hôm nay|ngay|bước đầu", last, re.IGNORECASE))
    c.add("Bridge có phương pháp/lộ trình", 20, bridge, "có bước cụ thể" if bridge else "nhảy thẳng sang lời kêu gọi")
    c.add("Bridge có bước làm được trong 7 ngày", 5, soon, "có bước gần" if soon else "thiếu bước gần")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


def check_sla(c):
    first = c.paras[0] if c.paras else ""
    story = bool(DATE_RE.search(first)) and has_any(first, ["tôi", "mình", "chúng tôi"])
    c.add("Story có mốc và người kể", 25, story, "có mốc + ngôi thứ nhất" if story else "thiếu mốc hoặc thiếu người kể")

    concrete = count_numbers(first) >= 1
    c.add("Story có chi tiết cụ thể", 15, concrete, "có chi tiết/số" if concrete else "chuyện chung chung")

    lesson = has_any(c.text, LESSON_MARKERS)
    one = lesson and len([s for s in c.sents if has_any(s, LESSON_MARKERS)]) <= 2
    c.add("Lesson phát biểu được", 25, lesson, "có câu nguyên tắc" if lesson else "thiếu bài học")
    c.add("Lesson gọn, không liệt kê nhiều bài", 10, one, "một bài học" if one else "rút ra nhiều bài")

    last = c.last_para()
    apply_ = has_any(last, APPLY_MARKERS)
    c.add("Application có bước áp dụng", 20, apply_, "có bước áp dụng" if apply_ else "kết bằng động viên")
    c.add("Application hướng tới người đọc", 5,
          has_any(last, ["bạn", "anh", "chị", "các bạn"]), "có gọi người đọc")

    leak = labels_leaked(c.raw)
    c.add("Không in nhãn cấu trúc", 5, leak is None, leak or "sạch")


FRAMEWORKS = {
    "PREP": ("Point · Reason · Example · Point", check_prep),
    "PAS": ("Problem · Agitate · Solution", check_pas),
    "SCQA": ("Situation · Complication · Question · Answer", check_scqa),
    "WSW": ("What · So What · Now What", check_wsw),
    "STAR": ("Situation · Task · Action · Result", check_star),
    "BAB": ("Before · After · Bridge", check_bab),
    "SLA": ("Story · Lesson · Application", check_sla),
}

ALIASES = {
    "WHAT-SO-WHAT-NOW-WHAT": "WSW",
    "WHAT_SO_WHAT_NOW_WHAT": "WSW",
    "WSWNW": "WSW",
    # Tài liệu và benchmarks dùng tên WSNW; nhận cả hai cách viết.
    "WSNW": "WSW",
    "WSW-NW": "WSW",
    "WSW_NW": "WSW",
    "WHAT-SO-WHAT": "WSW",
    "STORY-LESSON-APPLICATION": "SLA",
    "STORY_LESSON_APPLICATION": "SLA",
    "SLA": "SLA",
}


def resolve(name):
    key = name.strip().upper().replace(" ", "-")
    if key in FRAMEWORKS:
        return key
    if key in ALIASES:
        return ALIASES[key]
    return None


def run(path, framework):
    raw = open(path, encoding="utf-8").read()
    c = Checker(raw, raw)
    flow, fn = FRAMEWORKS[framework]
    fn(c)
    # Cổng chung cho mọi khung: mở bài bằng sáo ngữ thì chưa phải bản để trình.
    # Không có cổng này, một bản nháp đầy sáo vẫn lọt khung vì vẫn "đủ bước".
    first_low = c.first().lower().lstrip("\"'“-– ")
    opens_cliche = any(first_low.startswith(p) for p in CONTEXT_OPENERS)
    c.add("Không mở bài bằng sáo ngữ", 10, not opens_cliche,
          "câu 1 vào thẳng vấn đề" if not opens_cliche
          else f'mở bằng sáo ngữ: "{c.first()[:48]}…"')
    score = c.score()
    gate_ok = not opens_cliche
    return {
        "file": path,
        "framework": framework,
        "flow": flow,
        "score": score,
        "passed": score >= 75 and gate_ok,
        "checks": c.checks,
        "paragraphs": len(c.paras),
        "sentences": len(c.sents),
    }


def detect(path):
    """Chấm cả 7 khung, trả về danh sách đã sắp theo điểm giảm dần."""
    results = [run(path, fw) for fw in FRAMEWORKS]
    results.sort(key=lambda r: (-r["score"], r["framework"]))
    return results


def render(result):
    lines = []
    lines.append(f"File     : {result['file']}")
    lines.append(f"Khung    : {result['framework']} — {result['flow']}")
    lines.append(f"Đoạn/câu : {result['paragraphs']} đoạn, {result['sentences']} câu")
    lines.append("")
    verdict = "ĐẠT" if result["passed"] else "CHƯA ĐẠT"
    lines.append(f"Điểm khung: {result['score']:.1f}/100  [{verdict}]  (ngưỡng >= 75)")
    lines.append("")
    for ch in result["checks"]:
        mark = "x" if ch["passed"] else " "
        lines.append(f"  [{mark}] {ch['weight']:>2}đ  {ch['name']}")
        lines.append(f"         {ch['detail']}")
    failed = [ch for ch in result["checks"] if not ch["passed"]]
    if failed:
        lines.append("")
        lines.append(f"Cần sửa {len(failed)} mục. Xem references/01-thinking-frameworks.md, "
                     f"mục {result['framework']}.")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Kiểm bản viết có đi đúng luồng khung lập luận (0-100, đạt khi >= 75)."
    )
    ap.add_argument("file", nargs="?", help="tệp cần kiểm")
    ap.add_argument("--framework", "-f", help="PREP | PAS | SCQA | WSW | STAR | BAB | SLA")
    ap.add_argument("--json", action="store_true", help="xuất JSON")
    ap.add_argument("--list", action="store_true", help="liệt kê 7 khung rồi thoát")
    args = ap.parse_args()

    if args.list:
        for k, (flow, _) in FRAMEWORKS.items():
            print(f"{k:<6} {flow}")
        return 0

    if not args.file:
        ap.error("cần <file>; thêm --framework để chỉ định khung, bỏ trống để tự nhận diện")

    if not args.framework:
        try:
            ranked = detect(args.file)
        except OSError as e:
            print(f"Lỗi đọc tệp: {e}", file=sys.stderr)
            return 2

        if args.json:
            print(json.dumps({"file": args.file, "ranked": ranked[:3]},
                             ensure_ascii=False, indent=2))
            return 0 if ranked[0]["passed"] else 1

        print(f"File : {args.file}")
        print("Chưa chỉ định khung — chấm cả 7, ba khung khớp nhất:")
        print("-" * 66)
        for r in ranked[:3]:
            mark = "ĐẠT " if r["passed"] else "trượt"
            print(f"{mark}  {r['framework']:<5} {r['score']:>5.1f}/100  {r['flow']}")
        print("-" * 66)
        best = ranked[0]
        print(f"Khớp nhất: {best['framework']}. Chạy lại với --framework {best['framework']} để xem chi tiết.")
        return 0 if best["passed"] else 1

    fw = resolve(args.framework)
    if not fw:
        print(f"Khung không hợp lệ: {args.framework}", file=sys.stderr)
        print("Chọn một trong: " + ", ".join(FRAMEWORKS), file=sys.stderr)
        return 2

    try:
        result = run(args.file, fw)
    except OSError as e:
        print(f"Lỗi đọc tệp: {e}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render(result))

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
