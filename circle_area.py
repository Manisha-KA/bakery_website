import math

def circle_area():
    try:
        radius = float(input("Enter the radius of the circle: "))
        if radius < 0:
            print("Radius cannot be negative!")
            return
        
        area = math.pi * radius ** 2
        print(f"Area of circle with radius {radius} = {area:.2f}")
        
    except ValueError:
        print("Invalid input! Please enter a number.")

if __name__ == "__main__":
    circle_area()