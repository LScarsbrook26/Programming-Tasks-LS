"""
TASK: 01 Merge Sort

# Bubble Sort
Implement Bubble Sort:
- Do not use built-in sort()
- Count swaps

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

def buble():
    blist = []
    count = 0
    check = True
    while check == True:
        user = int(input("enter a number "))
        done = input("done = finished")
        blist.append(user)
        if done == "done":
            print(blist)
            for i in range(len(blist)):
                for u in range(len(blist)-1):
                    if blist[u] > blist[u + 1]:
                        temp = blist[u]
                        blist[u] = blist[u + 1]
                        blist[u + 1 ] = temp
                        count = count + 1
             check = False
         else:
             check = True
 return blist, count

sort = bubble()
print(sort)
    
            
        
