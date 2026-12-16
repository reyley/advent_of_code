from collections import Counter

from utils.utils import *

color_map = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}

def rearrange_line(line):
    c = Counter(line)
    new_line = "r"*c["r"] + "v"*c["v"] + "b"*c["b"] + "g"*c["g"] + "y"*c["y"] + "o"*c["o"]
    return new_line

def main(example=False):
    cur_location = "r"
    how_many_steps = 0
    for line in read_file(example):
        new_line = rearrange_line(line)
        for ch in new_line:
            if ch == cur_location:
                how_many_steps += 6
            else:
                how_many_steps += (color_map[ch] - color_map[cur_location]) % 6
                cur_location = ch
    print(how_many_steps)
    return how_many_steps


assert main(True) == 33
main()