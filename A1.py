def prints(n):
    if n<=0:
        return
    print("HI THERE!")
    print("\n")
    prints(n//2)
    prints(n//2)

prints(4)

# here n is input number
#This recursive function will take Time= T(n) = T(n / 2) + T(n / 2) + O(1) for 2 recursive calls