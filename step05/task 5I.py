# Rectangle area and perimeter

def calculate_area(width, height):
    return width * height

def calculate_perimeter(width, height):
    return 2 * (width + height)

print(f"Width: 12")
print(f"Height: 8.5")
area = calculate_area(12, 8.5)
perimeter = calculate_perimeter(12, 8.5)

print(f"Area:      {area}")
print(f"Perimeter: {perimeter}")