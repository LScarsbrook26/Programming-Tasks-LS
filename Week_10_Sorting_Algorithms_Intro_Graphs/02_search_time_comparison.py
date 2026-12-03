"""
TASK: 02 Search Time Comparison

# I would recommend creating a subprocedure for both of the function below, and store the results in a SQlite database for practice
Compare the performance of a search (no inbuilt functions) on a randomly generated list:
- Linear Search
- Binary Search
From list of sizes:
- 100
- 1000
- 5000
Then store the data after a series of samples, and compare performance in a .md file

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import random
def linear(size, search):
    llist = []
    count = 0
    for i in range(size):
        num = random.randint(1,1000)
        llist.append(num)
    print(llist)
    for j in range(len(llist)):
        if llist[j] == search:
            count = count
            return  "found at index:", j,"comparisions:", count
        else:
            count += 1
    return "not found"

def binary(size)





leng = int(input("enter size of list:")) 
look = int(input("enter num to look for:"))
lsort = linear(leng, look)
print(lsort)
