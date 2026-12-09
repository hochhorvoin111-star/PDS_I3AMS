with open("cities.txt", "w", encoding="utf-8") as f:
    f.write("Phnom Penh\n")
    f.write("Siem Reap\n")
    f.write("Battambang\n")

with open("cities.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)


import requests