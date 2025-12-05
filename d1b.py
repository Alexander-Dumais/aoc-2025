# AOC 2025
# Alexander Dumais
# Dwight says 0 marks if you don't add your name to every file. Line < 80 columns
# Day: 1.2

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
            change = (loc - int(line[1:]))
            count += abs(change // 100)
        else:
            change = (loc + int(line[1:]))
            count += change // 100
        loc = change % 100
       
        print('loc ', loc)
        print('count ', count)

    return count

if __name__ == '__main__':
    getfile = input()
    lines = read_input(getfile)
    result = rotations(lines)
    print('final result ', result)
