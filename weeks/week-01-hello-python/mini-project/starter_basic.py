"""Mini-project mức A: vẽ thẻ ASCII tĩnh bằng print()."""

greeting = "Xin chào Python!"
width = len(greeting) + 4
border = "+" + "-" * width + "+"

print(border)
print("|" + greeting.center(width) + "|")
print(border)
