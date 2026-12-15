#!/usr/bin/env python3
first_num = int(input("Enter the first number:"))
second_num = int(input("Enter the second number:"))

multi_num = first_num * second_num

if multi_num  > 0:
	print(f"{first_num} × {second_num} = {multi_num}")
	print("The result is positive.")
elif multi_num  < 0:
        print(f"{first_num} × {second_num} = {multi_num}")
        print("The result is negative.")
else:
        print(f"{first_num} × {second_num} = {multi_num}")
        print("The result is positive and negative.")
