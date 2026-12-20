file = open("story.txt", "r")

count = 0

for line in file:
    if line[0] != 'T':
        count += 1

file.close()

print("Number of lines not starting with 'T':", count)
