# Written Nov 4th, 2026 by Ashton Cross
# contact: ashton@ashtoncross.net
#          github.com/ashtoncross

from math import sqrt
from math import ceil

def main():
    input_file = open('../INPUT.txt', 'r')

    cone_notes = input_file.readline().strip()
    cone_list = cone_notes.split(',')

    cone_list = list(map(int, cone_list)) # assume all strings are valid

    missing_cones = [] # ints of missing cones go here
    for cones in cone_list:
        nearest_square = ceil(sqrt(cones)) # nearest square which would result in POSITIVE cones
        difference = nearest_square*nearest_square - cones
        missing_cones.append(difference)


    needed_cones = sum(missing_cones)

    print(needed_cones)


if __name__ == '__main__':
    main()

