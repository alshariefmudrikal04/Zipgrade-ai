#1. Sum of Negative Numbers
def pos_sum(nums):
    sum = 0
    for num in nums:
        if num < 0:
            sum += num
    return sum

num = int(input("Enter Number: "))
nums = []
for i in range(num):
    
    n = int(input(f"Enter Number {i+1}: "))
    nums.append(n)

sum = pos_sum(nums)

print(f"sum of all negative number: {sum}")


# # 2 Count Numbers Greater Than X



# def great(num,x):
#     greater = 0
#     for nums in num:
#        if nums < x:
#           greater +1
#     return greater





# num = int(input("Input Number: "))
# x = int(input("Input X number: "))

# nums = []
# for i in range(num):
#       n = int(input(f"Input Numbers{i+1}:"))
#       nums.append(n)


# gthanx = great(n,x)
# print(f"Number of Greater than x{gthanx} :")

