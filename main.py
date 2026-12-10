from random import randint
from time import sleep
from pynput import keyboard

SIZE_X = 30
SIZE_Y = 50

snake: list[tuple[int, int]] = [(10, 10)]


v = (1, 0)
running = True

def on_press(key):
    global v
    if key == keyboard.Key.up:
        v = (0, -1)
    elif key == keyboard.Key.down:
        v = (0, 1)
    elif key == keyboard.Key.left:
        v = (-1, 0)
    elif key == keyboard.Key.right:
        v = (1, 0)


def on_release(key):
    global running
    if key == keyboard.Key.esc:
        running = False
        return False


def clear():
    print("\033[K")
    for _ in range(SIZE_Y * 2):
        print("\033[F\033[F\033[K")

def gen_apple():
    reachable_x = range(2, SIZE_X, 2)

    while True:
        position = (randint(1, SIZE_X - 1), randint(1, SIZE_Y - 1))
        if position not in snake:
            return position

def game_loop():
    global snake
    global SIZE_X
    global SIZE_Y
    apple = gen_apple()

    while running:
        clear()
        head = (snake[0][0] + v[1], snake[0][1] + v[0])
        snake.insert(0, head)
        if head != apple:
            snake.pop()
        else:
            apple = gen_apple()

        for i in range(SIZE_X):
            print("\u25A1", end="")
            for j in range(SIZE_Y):
                if (i, j) in snake:
                    print("\u25A0 ", end="")
                elif (i, j) == apple:
                    print("\u25C0 ", end="")
                else:
                    print("  ", end="")
            print("\u25A1")

        score = len(snake)
        print("Score: " + str(score))

        if snake[0] in snake[1:]:
            break

        if snake[0][0] > SIZE_X or snake[0][0] < 0:
            break

        if snake [0][1] > SIZE_Y or snake [0][1] < 0:
            break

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