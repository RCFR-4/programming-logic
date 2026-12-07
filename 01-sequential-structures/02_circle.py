# Write a program that reads the radius of a circle, calculates its area and circumference, and displays the results.

import math

radius = float(input("Enter the circle radius: "))

area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print(f"\nArea: {area:.2f}")
print(f"Circumference: {circumference:.2f}\n")