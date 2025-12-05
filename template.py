# AOC 2025
# Alexander Dumais
# Dwight says 0 marks if you don't add your name to every file. Line < 80 columns
# Day:

def read_input(filename):
    lines = []

    with open(filename, 'r') as file:
        for line in file:
            lines.append(line.strip())

    return lines

if __name__ == '__main__':
    getfile = input()

    lines = read_input(getfile)

    print(lines)
