"""Exercise 01: list create, read, update and delete."""

subjects = ["Toán", "Văn", "Anh"]

subjects.append("Lý")
subjects.insert(1, "Hóa")
print("Sau thêm:", subjects[0], subjects[-1], subjects[1:-1])

subjects[0] = "Toán nâng cao"
print("Sau sửa:", subjects[0], subjects[-1], subjects[1:-1])

subjects.remove("Văn")
removed = subjects.pop()
print("Đã lấy:", removed, "| Đầu/cuối/giữa:", subjects[0], subjects[-1], subjects[1:-1])

print(subjects)
