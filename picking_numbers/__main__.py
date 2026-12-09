# #!/bin/python3

import math
import os
import random
import re
import sys



# # Complete the 'pickingNumbers' function below.
# #
# # The function is expected to return an INTEGER.
# # The function accepts INTEGER_ARRAY a as parameter.



from collections import Counter #to Count the numbers in list
def pickingNumbers(a): # Count how many times each number appears.
        arr = Counter(a)
        maxnum = 0 
        for i in range(1, 100): #constrain loop
            maxnum = max(maxnum, arr[i] + arr[i + 1])  #it will count how many times pair with difference `<= 1` will Appeare 
        return maxnum  #max time pair appers return 
pass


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
