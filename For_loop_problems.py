# 1. Sum of Elements

# Given a list of numbers, calculate the sum of all elements using a single for loop.

nums = [1,2,3,4,5]

sum = 0

for i in range(len(nums)):
    sum+=nums[i]

print(sum)

# 2. Count Even Numbers

# Given a list of numbers, count how many numbers are even.

count = 0

nums = [1,2,3,4,5]

for i in range(len(nums)):
    if nums[i]%2 == 0:
        count+=1

print(count)

# 3. Count Odd Numbers

# Given a list of numbers, count how many numbers are odd.

nums = [1,2,3,4,5]

for i in range(len(nums)):
    if nums[i]%2 != 0:
        count+=1

print(count)

# 4. Find the Largest Number
# Given a list of numbers, find the largest number using a single for loop.

max = nums[0]
nums = [1,2,3,4,5]

for i in range(1,len(nums)):
    if max<nums[i]:
        max = nums[i]

print("max = ",max)

# 5. Find the Smallest Number

# Given a list of numbers, find the smallest number using a single for loop.

min = nums[0]
nums = [1,2,3,4,5]

for i in range(1,len(nums)):
    if min>nums[i]:
        min = nums[i]

print("min = ",min)


# 6. Count Positive Numbers

# Given a list of numbers, count how many numbers are positive.

count = 0
nums = [-1,2,-3,4,5]

for i in range(len(nums)):
    if nums[i]>0:
        count+=1

print(count)

# 7. Count Negative Numbers

# Given a list of numbers, count how many numbers are negative.

count = 0
nums = [-1,2,-3,4,5]

for i in range(len(nums)):
    if nums[i]<0:
        count+=1

print(count)

# 8. Count Zeros

# Given a list of numbers, count how many elements are equal to zero.

count = 0
nums = [-1,2,-3,4,5,0]

for i in range(len(nums)):
    if nums[i] == 0:
        count+=1

print(count)

# 9. Sum of Even Numbers

# Given a list of numbers, calculate the sum of only the even numbers.

sum  = 0
nums = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(nums)):
    if nums[i]%2 == 0:
        sum+=nums[i]

print("sum of even nums = ",sum)


# 10. Sum of Odd Numbers

# Given a list of numbers, calculate the sum of only the odd numbers.

sum  = 0
nums = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(nums)):
    if nums[i]%2 != 0:
        sum+=nums[i]

print("sum of odd nums = ",sum)

# 11. Sum of Numbers at Odd Indices

# Given a list of numbers, calculate the sum of elements present at odd indices (1, 3, 5, 7...).

sum = 0
nums = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(nums)):
    if i%2 != 0:
        sum+=nums[i]

print(sum)

# 12. Sum of Numbers at Even Indices

# Given a list of numbers, calculate the sum of elements present at even indices (0, 2, 4, 6...).


sum = 0
nums = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(nums)):
    if i%2 == 0:
        sum+=nums[i]

print(sum)

# 13. Count Numbers Divisible by Both 3 and 5

# Given a list of integers, count how many numbers are divisible by both 3 and 5.

count = 0
nums = [1,2,3,4,5,6,7,8,9,10,30,15]

for i in range(len(nums)):
    if nums[i]%3 == 0 and nums[i]%5 == 0:
        count+=1

print("numbers divisible by 3 and 5 are: ",count)

# 14. Find the Difference Between Even and Odd Sums

# Given a list of integers, calculate the sum of even numbers and odd numbers separately, then find their difference.

esum = 0
osum = 0
nums = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(nums)):
    if nums[i]%2 == 0:
        esum += nums[i]
    else:
        osum += nums[i]

print("difference between even and odd sum: ",esum-osum)

# 15. Count Multiples of 2, 3 and 5

# Given a list, count how many numbers are divisible by 2, 3, and 5 separately.

nums = [1,2,3,4,5,6,7,8,9,10]

count2 = 0
count3 = 0
count5 = 0

for i in range(len(nums)):
    if nums[i]%2 == 0:
        count2+=1
    if nums[i]%3 == 0:
        count3+=1
    if nums[i]%5 == 0:
        count5+=1

print("number of elements divisble by 2 : ",count2)
print("number of elements divisble by 3 : ",count3)
print("number of elements divisble by 5 : ",count5)


# 16. Sum of Digits

# Given a positive integer, calculate the sum of its digits using a single for loop.

nums = 121
sum = 0
while nums>0:
    sum += nums%10
    nums = nums//10

print("sum of digits : ",sum)


# 17. Count Multiples of 3, 5 and Both

# Given a list of numbers, count:

# Numbers divisible by 3 only.

# Numbers divisible by 5 only.

# Numbers divisible by both 3 and 5.

count3 = 0
count5 = 0
count35 = 0
nums = [1,2,3,4,5,6,7,8,9,10,15]

for i in range(len(nums)):
    if nums[i]%3 == 0 and nums[i]%5 == 0:
            count35 += 1
    elif nums[i]%3 == 0:
        count3 += 1
    elif nums[i]%5 == 0:
        count5 += 1

print("Numbers divisible by 3 only : ",count3)
print("Numbers divisible by 5 only : ",count5)
print("Numbers divisible by both 3 and 5 : ",count35)



# 18. Find the First Negative Number

# Given a list of integers, find the first negative number without using break.

number = 1
nums = [1,2,3,-4,5,6,-7,8,9]

for i in range(len(nums)):
    if number>0 and nums[i]<0:
        number = nums[i]

print("first negative number: ",number)

    


# 19. Calculate the Average of Positive Numbers
# Given a list of integers, calculate the average of only positive numbers.

count = 0
sum = 0
nums = [1,2,3,-4,5,6,-7,8,9]

for i in range(len(nums)):
    if nums[i]>0:
        sum += nums[i]
        count += 1

print("Average of Positive Numbers : ",sum/count)



# 20. Count Numbers with Even Digits

# Given a list of positive integers, count how many numbers contain an even digit in their last position.

count = 0

nums =  [1,2,3,4,5,6,7,8,9]

for i in range(len(nums)):
    if nums[i]%2 == 0:
        count+=1

print("count of numbers containing an even digit in their last position : ",count)

# 21. Count Numbers Divisible by 7 but Not by 10

# Given a list of integers, count how many numbers are divisible by 7 but not divisible by 10.

nums = [14,20,35,70,49,100,21]
count = 0

for i in range(len(nums)):
    if nums[i]%7 == 0 and nums[i]%10 != 0:
        count+=1

print(count)
    



# 22. Count Numbers Divisible by 3 but Not by 5
# Given a list, count how many numbers are divisible by 3 but not divisible by 5.

nums = [1,2,3,4,5,6,7,8,9,10,15]
count = 0

for i in range(len(nums)):
    if nums[i]%3 == 0 and nums[i]%5 != 0:
        count+=1

print(count)

# 23. Find the Second Largest Number
# Given a list of distinct numbers, find the second-largest number using a single for loop.

max = nums[0]
max2 = nums[0]
nums = [1,2,10,3,4,5]

for i in range(1,len(nums)):
    if max<nums[i]:
        max2 = max
        max = nums[i]
    elif max2<nums[i]:
        max2 = nums[i]

print("second largest element = ", max2)



# 24. Sum of Numbers Between Two Values
# Given a list and two numbers a and b, calculate the sum of all elements that fall between a and b (inclusive).

nums = [10, 25, 5, 40, 15, 30, 8]
a = 10
b = 30

total = 0

for i in range(len(nums)):
    if nums[i] >= a and nums[i] <= b:
        total += nums[i]

print("Sum =", total)

# 25. Find the Largest Even Number
# Given a list, find the largest even number. If no even number exists, print -1.


nums = [11, 23, 46, 17, 82, 35, 64]

largest_even = -1

for i in range(len(nums)):
    if nums[i] % 2 == 0:
        if largest_even == -1 or nums[i] > largest_even:
            largest_even = nums[i]

print("Largest even number =", largest_even)

# 26. Count Numbers Greater Than Their Previous Element
# Given a list, count how many elements are greater than the element immediately before them. Ignore the first element.

nums = [10, 20, 15, 25, 30, 12, 40]

count = 0

for i in range(1, len(nums)):
    if nums[i] > nums[i-1]:
        count += 1

print("Count =", count)

# 27. Calculate the Sum of Squares
# Given a list of numbers, calculate the sum of squares of all odd numbers.

nums = [2, 3, 5, 8, 7, 10, 9]

total = 0

for i in range(len(nums)):
    if nums[i] % 2 != 0:
        total += nums[i] * nums[i]

print("Sum of squares =", total)

# 28. Count Numbers Whose Square Is Greater Than 100
# Given a list of numbers, count how many elements have a square greater than 100.

nums = [2, 5, 11, 8, 15, 3, 12, 4]

count = 0

for i in range(len(nums)):
    if nums[i] * nums[i] > 100:
        count += 1

print("Count =", count)

# 29. Count Numbers Whose Last Digit Is 5
# Given a list of integers, count how many numbers have 5 as their last digit.

nums = [15, 22, 35, 48, 55, 60, 75, 91]

count = 0

for i in range(len(nums)):
    if nums[i] % 10 == 5:
        count += 1

print("Count =", count)

# 30. Find the Longest Positive Sequence
# Given a list containing positive, negative, and zero values, find the maximum number of consecutive positive elements.


nums = [2, 3, 5, -1, 4, 6, 8, 9, 0, 7, 10]

count = 0
max_count = 0

for i in range(len(nums)):
    if nums[i] > 0:
        count += 1

        if count > max_count:
            max_count = count
    else:
        count = 0

print("Longest positive sequence =", max_count)