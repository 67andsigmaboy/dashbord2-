import math

def calculate_area():
    print("--- Area Calculator ---")
    print("1. Rectangle")
    print("2. Circle")
    print("3. Triangle")
    print("4. Square")
    
    choice = input("Select a shape (1-4): ")

    if choice == '1':
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        area = length * width
        print(f"The area of the rectangle is: {area}")

    elif choice == '2':
        radius = float(input("Enter radius: "))
        area = math.pi * (radius ** 2)
        print(f"The area of the circle is: {area:.2f}")

    elif choice == '3':
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        area = 0.5 * base * height
        print(f"The area of the triangle is: {area}")

    elif choice == '4':
        side = float(input("Enter side length: "))
        area = side ** 2
        print(f"The area of the square is: {area}")

    else:
        print("Invalid choice!")

if __name__ == "__main__":
    calculate_area()