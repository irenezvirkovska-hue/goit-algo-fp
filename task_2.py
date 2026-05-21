import turtle


def draw_branch(branch_length, level):
    """
    Рекурсивно малює гілки дерева Піфагора.

    branch_length - довжина поточної гілки
    level - рівень рекурсії
    """

    # Базовий випадок: якщо рівень 0, зупиняємо рекурсію
    if level == 0:
        return

    # Малюємо основну гілку
    turtle.forward(branch_length)

    # Права гілка
    turtle.right(45)
    draw_branch(branch_length * 0.7, level - 1)

    # Ліва гілка
    turtle.left(90)
    draw_branch(branch_length * 0.7, level - 1)

    # Повертаємо turtle у початковий напрямок
    turtle.right(45)

    # Повертаємося назад до основи гілки
    turtle.backward(branch_length)


def main():
    # Користувач вводить рівень рекурсії
    level = int(input("Введіть рівень рекурсії для дерева Піфагора: "))

    # Налаштування вікна
    turtle.title("Фрактал: дерево Піфагора")
    turtle.speed(0)
    turtle.left(90)
    turtle.color("purple")
    turtle.pensize(2)

    # Початкова позиція
    turtle.penup()
    turtle.goto(0, -250)
    turtle.pendown()

    # Запуск малювання
    draw_branch(120, level)

    turtle.done()


if __name__ == "__main__":
    main()