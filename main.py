from random import randint
from time import sleep
from pynput import keyboard
import os

SIZE_X = 50
SIZE_Y = 30

snake: list[tuple[int, int]] = [(10, 10)]


v = (1, 0)
update = False
running = True

def on_press(key):
    global v
    global update
    if key == keyboard.Key.up and v[0] and update:
        update = False
        v = (0, -1)
    elif key == keyboard.Key.down and v[0] and update:
        update = False
        v = (0, 1)
    elif key == keyboard.Key.left and v[1] and update:
        update = False
        v = (-1, 0)
    elif key == keyboard.Key.right and v[1] and update:
        update = False
        v = (1, 0)


def on_release(key):
    global running
    if key == keyboard.Key.esc:
        running = False
        return False

def optimized_gen(snake: list[tuple[int, int]], apple, old_tail):
    ys = [old_tail[1], snake[0][1], apple[1]]
    ys.sort(reverse = True)
    pos = SIZE_Y + 2

    for y in ys:
        line = ""
        for i in range(SIZE_X):
            if (i, y) in snake:
                line += "\u25A0 "
            elif (i, y) == apple:
                line += "\u25C0 "
            else:
                line += "  "
        print("\033[F" * (pos - y) + "\u25A1" + line + "\u25A1")
        pos = y + 1

    print("\033[E" * ((SIZE_Y - pos) + 1), end="", flush=True)

    # for y_coord in ys:
    #     for _ in range(y_coord - pos):
    #         print("\033[F\033[F")
    #         pos += 1
    #     print("\033[K CLEAR")

    # for y_coord in range(SIZE_Y + 1):
    #     print("\033[F\033[F\033[K")

def gen(snake, apple):
    for i in range(SIZE_X + 2):
        print("\u25A1 ", end="")
    print()
    for j in range(SIZE_Y):
        print("\u25A1", end="")
        for i in range(SIZE_X):
            if (i, j) in snake:
                print("\u25A0 ", end="")
            elif (i, j) == apple:
                print("\u25C0 ", end="")
            else:
                print("  ", end="")
        print("\u25A1")
    for i in range(SIZE_X + 2):
        print("\u25A1 ", end="")
    print()

def clear():
    os.system("clear")

def gen_apple() -> tuple[int, int]:
    return (randint(1, SIZE_X-1), randint(1, SIZE_Y-1))
    # while True:
    #     position = (randint(1, SIZE_X - 1), randint(1, SIZE_Y - 1))
    #     if position not in snake:
    #         return position

def game_loop():
    global snake
    global SIZE_X
    global SIZE_Y
    global update
    apple = gen_apple()
    gen(snake, apple)
    clear()

    count = 0
    while running:
        old_tail = snake[-1]
        head = (snake[0][0] + v[0], snake[0][1] + v[1])
        snake.insert(0, head)
        if head != apple:
            snake.pop()
        else:
            apple = gen_apple()
        update = True

        if count % 60:
            optimized_gen(snake, apple, old_tail)
        else:
            clear()
            gen(snake, apple)

        score = len(snake)
        print("Score: " + str(score))

        if snake[0] in snake[1:]:
            break
        if snake[0][0] > SIZE_X or snake[0][0] < 0:
            break
        if snake [0][1] > SIZE_Y or snake [0][1] < 0:
            break

        count += 1

        if score < 5:
            sleep(.2)
        elif score < 10:
            sleep(.15)
        elif score < 15:
            sleep(.1)
        else:
            sleep(.05)
    clear()
    print("Game Over!")


if __name__ == "__main__":
    listener = keyboard.Listener(on_press=on_press, on_release=on_release)
    listener.start()
    try:
        game_loop()
    finally:
        listener.stop()
        clear()
        print("Game Over!!!")