# AOC 2025
# Alexander Dumais
# Dwight says 0 marks if you don't add your name to every file. Line < 80 columns
# Day: 2a

def read_input(filename):
    lines = []

    with open(filename, 'r') as file:
        for line in file:
            lines.append(line.strip())

    return lines

def split_line(line):
    tt = line.maketrans("", "", "[](){}")
    ls = line.translate(tt).split(' ')
    
    tt2 = ls[0].maketrans(".#", "01")
    m = ls[0].translate(tt2)
    
    bs = []
    for b in ls[1:-1]:
        bs.append(tuple(map(int, b.split(","))))
    
    j = tuple(map(int, ls[-1].split(",")))
    
    return m, bs, j

def buttons_to_binary(buttons, num_bits):
    """
    I only added a docstring to this fucntion for my own sake.
    translate the button tuples to integer representations via bianry operators
    Examples of input vs translations:
        (3,)    | '...#' -> 1
        (1,3)   | '.#.#' -> 5
        (0,2,3) | '#.##' -> 7
    pre:
        buttons - a list of number tuples that represent the lights each button
            toggles. E.g. (0,3) would toggle lights from '....' to '#..#'
        num_bits - the number of lights in this machine, represented as bits
            because I have over complicated this problem.
    post:
        a list of integers that, when used in bitwise XOR operations, will
        result i the toggling of lights on or off.
    """
    bbs = []
    for button in buttons:
        base = 0
        for num in button:
            temp = 1
            temp <<= num_bits - num - 1
            base |= temp
        bbs.append(base)

    print(bbs)


def solve_machine(lights, buttons, joltage):
    lights = lights.translate(lights.maketrans(".#", "01"))
    #print(lights, buttons, joltage)
    buttons_to_binary(buttons, len(lights))

    #temp return val
    return 1

if __name__ == '__main__':
    getfile = input()

    lines = read_input(getfile)

    print(sum([solve_machine(*split_line(line)) for line in lines]))
    #for line in lines:
    #    solve_machine(*split_line(line))
            
