# Read a circle's radius and calculate its area and circumference using math.pi and exponentiation.

import math

radius = float(input("Enter the circle radius: "))

area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print(f"\nArea: {area:.2f}")
print(f"Circumference: {circumference:.2f}\n")