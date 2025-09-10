import turtle
import argparse

def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3.0
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)
        t.right(120)
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)

def koch_snowflake(t, length, level):
    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)

def main():
    parser = argparse.ArgumentParser(description="Сніжинка Коха")
    parser.add_argument("--level", "-l", type=int, default=3, help="Рівень рекурсії")
    parser.add_argument("--size", "-s", type=int, default=300, help="Розмір сторони")
    args = parser.parse_args()

    screen = turtle.Screen()
    screen.title("Сніжинка Коха")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-args.size // 2, args.size // 3)
    t.pendown()

    koch_snowflake(t, args.size, args.level)
    screen.mainloop()

if __name__ == "__main__":
    main()

