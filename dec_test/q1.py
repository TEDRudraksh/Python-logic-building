# Q1. Array Problem – Find the Longest Subarray with a Given Sum (20 Marks)
# You are given an array of positive integers and a target sum K.

# Write a Python program to find the length of the longest contiguous subarray whose sum is equal to the given target sum.

# Input:
# arr = [1, 2, 3, 1, 1, 1, 1, 2, 3]k = 5


# Expected Output:
# Longest subarray length: 4

arr = [1,2,3,1,1,1,1,2,3]
k = 5

a = 0 
sum = 0
max_l = 0
for i in range(len(arr)):
    sum+=arr[i]
    while sum>k and a<=i:
        sum-=arr[a]
        a+=1

    if sum == k:
        max_l = max(max_l,i-a+1)
        

print(max_l)

    