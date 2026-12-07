"""Lab 03 — re.fullmatch: mã sự kiện giả lập 'EV-' + ba chữ số ASCII.

Nhập "EV-123" -> "Mã hợp lệ: EV-123".
Nhập "EV-12", "EV-123X", "XEV-123" -> "Mã không hợp lệ".
Không phải chuẩn vé sự kiện ngoài đời.
"""

import re

code = input("Mã vé: ").strip()

if re.fullmatch(r"EV-[0-9]{3}", code):
    print(f"Mã hợp lệ: {code}")
else:
    print("Mã không hợp lệ")
