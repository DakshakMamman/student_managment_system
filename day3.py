numbers = [100, 10, 6,8,9]

def total(nums):
    total = 0
    for num in nums:
        total +=num
    print(total)
total(numbers) 



tithes = [100, 1000, 600,800,900] 

def total(amount):
    total_amount = 0
    for cash in amount:
        total_amount += cash
    return total_amount 
result =total(tithes)
print(result) 

def percentage(tithe):
    tithe_percent = 0.1 * total(tithe)
    print(tithe_percent)
percentage(tithes)



fruits= ["apple", "banana", "cherry", "orange"] 

def get_first_items(items):
    return fruits[0]
new_fruit = get_first_items(fruits)
print(new_fruit) 



max_num = [9,10,4]
largest = max_num[0]
for num in max_num:
    if num > largest:
        largest = num
print(largest)

number= [10, 2, 100, 4]
def largest_number(num):
    largest = number[0]
    for num in number:
        if num > largest:
            largest = num
    print(largest)
largest_number(number)


def task10_multiply_list(numbers):
    """
    Task 10:
    Write a function that accepts a list of numbers as a parameter
    and returns the product of all the numbers in the list.
    Example: multiply_list([1, 2, 3, 4]) → 24
    """
    product = 1
    for num in numbers:
        product *= num
    return product

result = task10_multiply_list([1,2,3,4,])
print(result)
