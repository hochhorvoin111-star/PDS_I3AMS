
with open("cities.txt") as f:
    lines = f.readlines()          # list of lines
print(lines)

with open("cities.txt") as f:
    for line in f:                 # one line at a time
        print(line.strip())         # remove the \n

