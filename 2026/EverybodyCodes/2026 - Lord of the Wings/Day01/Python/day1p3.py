# Written Nov 4th, 2026 by Ashton Cross
# contact: ashton@ashtoncross.net
#          github.com/ashtoncross

# normally i tried to do these mathematically. however this one was
# tricky. I tried a ton of different solutions and felt like i was
# going crazy. However, I realized I was using the wrong problem
# set. I don't know if my "smarter" math solutions were right because
# i was testing the wrong numbers, but what i do know is that this
# version works.

from math import sqrt
from math import ceil

def main():
    input_file = open('../INPUTp3.txt', 'r')

    cone_notes = input_file.readline().strip()
    cone_list = cone_notes.split(',')

    cone_list = list(map(int, cone_list)) # assume all strings are valid
    
    missing_cones = [] # ints of missing cones go here
    for cones in cone_list:

        i = 3
        while True:
            if (i*i - 1) >= cones: break
            i += 2


        difference = (i*i - 1) - cones
        missing_cones.append(difference)


    needed_cones = sum(missing_cones)

    print(needed_cones)


if __name__ == '__main__':
    main()

