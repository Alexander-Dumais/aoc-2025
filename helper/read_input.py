def read_input(filename):
    lines = []

    with open(filename, 'r') as file:
        for line in file:
            lines.append(line.strip())

    return lines

