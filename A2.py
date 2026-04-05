def sum_n(n):
    return n * (n+1)//2

print("Sum of first n numbers : ",sum_n(5))

# space complexity = Θ (1) as there is no repeatation

#A3.py

def array_sum(w):
    total=0
    for i in w:
        total+=i
    return total
w=[1,3,5,7,9]
print("Sum of Array is: ",array_sum(w))

#seace complexity-Acn) as there are a numbers in array given as input

#A4.py

def summ(m):
    if m<=0:
        return 0
    return m + summ(m-1)
print("The Recursive sum (m=9): ",summ(9))

##space complexity=0(n)