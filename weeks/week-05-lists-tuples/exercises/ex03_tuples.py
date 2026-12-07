"""Exercise 03: tuple, packing and unpacking."""

coordinate = (3, 7)

x, y = coordinate

name, age, topic = ("An", 20, "Python")
profile: tuple[str, int, str] = (name, age, topic)
unpacked_name, unpacked_age, unpacked_topic = profile

left = "A"
right = "B"
left, right = right, left

print(x, y, profile, unpacked_name, unpacked_age, unpacked_topic, left, right)
