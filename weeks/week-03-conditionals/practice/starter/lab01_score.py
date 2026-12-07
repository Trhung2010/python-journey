"""Lab 01 — Xếp loại điểm giả lập. Đọc PRACTICE-GUIDE.md trước khi làm.

Input: một chuỗi điểm nguyên từ 0 đến 10.
Ngưỡng học code: >=8 Giỏi; >=5 Đạt; còn lại Cần luyện tập.
Dữ liệu sai: "Điểm không hợp lệ".
"""

score_text = input("Điểm: ").strip()

if not (score_text.isascii() and score_text.isdigit()):
    print("Điểm không hợp lệ")
else:
    score = int(score_text)
    if score < 0 or score > 10:
        print("Điểm không hợp lệ")
    elif score >= 8:
        print("Giỏi")
    elif score >= 5:
        print("Đạt")
    else:
        print("Cần luyện tập")
