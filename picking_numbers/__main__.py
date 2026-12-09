#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'pickingNumbers' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY a as parameter.
#

def pickingNumbers(a):
    freq  =  {}
    for i in a:
        freq[i] = freq.get(i, 0) + 1
    
    max_count = 0

    for i in freq:
        cnt = freq[i] + freq.get(i + 1, 0)
        if cnt > max_count:
            max_count = cnt
    return max_count


if __name__ == '__main__':
    # HackerRank writes to OUTPUT_PATH; fall back to stdout when running locally.
    output_path = os.environ.get('OUTPUT_PATH')
    fptr = open(output_path, 'w') if output_path else sys.stdout

    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    result = pickingNumbers(a)

    fptr.write(str(result) + '\n')

    if fptr is not sys.stdout:
        fptr.close()
