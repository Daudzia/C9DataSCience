def findMissing(arr,n):
    xor1 = 0
    xor2 = 0
    for i in range(1, n+1):
        xor1 ^= i
    for num in arr:
        xor2 ^= num
    return xor1^xor2
arr=[1,2,3,4,5,6,7,8,10]
n = 10
print("Missing number is, ", findMissing(arr,n))