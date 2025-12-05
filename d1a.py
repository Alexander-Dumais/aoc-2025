# AOC 2025
# Alexander Dumais
# Dwight says 0 marks if you don't add your name to every file. Line < 80 columns
# Day: 1.1

def read_input(filename):
    lines = []
    with open(filename, 'r') as file:
        for line in file:
            lines.append(line.strip())
    return lines

def rotations(lines, loc=50):
    count = 0
    for line in lines:
        if line[0] == 'L':
            loc = (loc - int(line[1:])) % 100
        else:
            loc = (loc + int(line[1:])) % 100
        
        if loc == 0:
            count += 1

    return count

if __name__ == '__main__':
    getfile = input()
    lines = read_input(getfile)
    result = rotations(lines)
    print(result)
