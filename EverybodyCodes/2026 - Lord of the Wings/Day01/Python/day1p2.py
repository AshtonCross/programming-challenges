# Written Nov 4th, 2026 by Ashton Cross
# contact: ashton@ashtoncross.net
#          github.com/ashtoncross

# this one describes a sequence which looks like: 
# a_n = 4n - 4, for n >= 3 and n is a natural number.

# we use the inverse of this sequence to find the closest match, and
# then find the difference and add it up.

from math import sqrt
from math import ceil

def main():
    input_file = open('../INPUTp2.txt', 'r')

    cone_notes = input_file.readline().strip()
    cone_list = cone_notes.split(',')

    cone_list = list(map(int, cone_list)) # assume all strings are valid

    missing_cones = [] # ints of missing cones go here
    for cones in cone_list:
        nearest_area = ceil((cones + 4) / 4) # area - 4, but in reverse

        if nearest_area < 3: nearest_area = 3 # stops 2x2 edgecase which mathematically "works"

        difference = (nearest_area*4-4) - cones
        missing_cones.append(difference)


    needed_cones = sum(missing_cones)

    print(needed_cones)


if __name__ == '__main__':
    main()

