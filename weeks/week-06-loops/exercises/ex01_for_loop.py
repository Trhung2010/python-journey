"""Exercise 01: for, range, enumerate and zip."""

topics = ["loops", "enumerate", "zip"]
scores = [7, 8, 9]

for i in range(1, 6):
    print(i)

for pos, topic in enumerate(topics, start=1):
    print(f"{pos}. {topic}")

for topic, score in zip(topics, scores, strict=True):
    print(f"{topic}: {score}")

print(topics, scores)
