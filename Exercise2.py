
import turtle
import argparse

def koch_curve(t, lenght, level):
    if level == 0:
        t.forward(lenght)
    else:
        lenght /= 3.0
        koch_curve(t, lenght, level-1)
        t.left(60)
        koch_curve(t, lenght, level-1)
        t.right(120)
        koch_curve(t, lenght, level-1)
        t.left(60)
        koch_curve(t, lenght, level-1)

def koch_snowflake(t, lenght, level):
    for _ in range(3):
        koch_curve(t, lenght, level)
        t.right(120)

def main():
    parser = argparse.ArgumentParser(description="Draw a Koch snowflake.")
    parser.add_argument("length", type=float, help="Length of each side of the snowflake.")
    parser.add_argument("level", type=int, help="Recursion level for the Koch curve.")
    args = parser.parse_args()

    length = args.length
    level = args.level

    window = turtle.Screen()
    window.title("Koch Snowflake")
    
    t = turtle.Turtle()
    t.speed(0)  # Fastest drawing speed
    t.penup()
    t.goto(-length/2, length/3)  # Center the snowflake
    t.pendown()

    koch_snowflake(t, length, level)

    screen.mainloop()

if __name__ == "__main__":
    main()