# Python 3
import argparse
import turtle


def koch(length: float, level: int):
    if level == 0:
        turtle.forward(length)
    else:
        koch(length / 3, level - 1)
        turtle.left(60)
        koch(length / 3, level - 1)
        turtle.right(120)
        koch(length / 3, level - 1)
        turtle.left(60)
        koch(length / 3, level - 1)


def draw_snowflake(size: float, level: int):
    for _ in range(3):
        koch(size, level)
        turtle.right(120)


def main():
    parser = argparse.ArgumentParser(description="Draw Koch snowflake with recursion.")
    parser.add_argument(
        "level",
        type=int,
        nargs="?",
        default=3,
        help="recursion level (>=0), default: 3",
    )
    args = parser.parse_args()

    level = max(0, args.level)

    turtle.setup(width=800, height=800)
    turtle.speed(0)
    turtle.hideturtle()
    turtle.penup()
    turtle.goto(-250, 150)  # приблизне позиціонування
    turtle.pendown()

    draw_snowflake(size=500, level=level)

    turtle.done()


if __name__ == "__main__":
    main()
