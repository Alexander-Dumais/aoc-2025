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
    dial_size = 100
    for line in lines:
        rotations_val = int(line[1:])

        # Lol I hate this. It feels like it should have been so easy
        if line[0] == 'L':
            true_loc = (loc - rotations_val)
            if loc == 0: 
                count += rotations_val // dial_size
            elif rotations_val > loc: # I wasted so much paper
                count += ((rotations_val - loc - 1) // dial_size) + 1
                if true_loc % dial_size == 0:
                    count += 1
            elif rotations_val == loc:
                count += 1
            loc = true_loc % dial_size
        # But this is beautiful
        else:
            true_loc = (loc + rotations_val)
            count += true_loc // dial_size
            loc = true_loc % dial_size
        
        print('true_loc ', true_loc) 
        print('loc ', loc)
        print('count ', count, end='\n\n')

    return count

if __name__ == '__main__':
    getfile = input()
    lines = read_input(getfile)
    result = rotations(lines)
    print('final result ', result)
