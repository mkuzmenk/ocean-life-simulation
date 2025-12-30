
def say_error(num):
    if num == 1:
        print('Введіть натуральне значення!\n')

    elif num == 2:
        print('Перевищено ліміт!\n')

    elif num == 3:
        print("Кількість об'єктів більше ніж розмір океану! Введіть правильні значення\n")

    elif num == 4:
        print('Неправильна опція!')


def say_message(num):
    if num == 1:
        print('Введіть значення для симуляції або натисніть <Enter> для стандартних значень.\n')



def input_prey():
    num_prey = input_item(1)

    if num_prey == '':
        num_prey = 150

    return num_prey

def input_predator():
    num_predators = input_item(2)

    if num_predators == '':
        num_predators = 15

    return num_predators

def input_obstacle():
    num_obstacles = input_item(3)

    if num_obstacles == '':
        num_obstacles = 20

    return num_obstacles


def input_item(thing):

    if thing == 1:
        thing_variant = 'здобичі'

    elif thing == 2:
        thing_variant = 'хижаків'

    elif thing == 3:
        thing_variant = 'перешкод'


    num_item = input(f'Введіть к-сть {thing_variant}: ')

    if not num_item.isdigit() and num_item != '':
        say_error(1)
        return input_item(thing)

    elif num_item.isdigit():
        num_item = int(num_item)

    return num_item


def input_rows():

    num_rows = input('Введіть к-сть рядків (25 максимум): ')


    if not num_rows.isdigit() and num_rows != '':
        say_error(1)
        return input_rows()


    if num_rows == '':
        num_rows = 25

    else:
        num_rows = int(num_rows)

    if num_rows > 25 or num_rows <= 0:
        say_error(2)
        return input_rows()


    return num_rows


def input_columns():
    num_columns = input('Введіть к-сть стовпців (70 максимум): ')

    if not num_columns.isdigit() and num_columns != '':
        say_error(1)
        return input_columns()

    if num_columns == '':
        num_columns = 70

    else:
        num_columns = int(num_columns)

    if num_columns > 70 or num_columns <= 0:
        say_error(2)
        return input_columns()

    return num_columns

def get_every_input_info():
    cycle = True

    while cycle:
        num_prey = input_prey()
        num_predators = input_predator()
        num_obstacles = input_obstacle()

        num_rows = input_rows()
        num_columns = input_columns()

        if num_prey + num_predators + num_obstacles > num_rows * num_columns:
            say_error(3)

        else:
            cycle = False

    return num_prey, num_predators, num_obstacles, num_rows, num_columns


def input_iterations():

    iterations = input('Введіть к-сть ітерацій (20 по замовчуванню): ')

    if not iterations.isdigit() and iterations != '':
        say_error(1)
        return input_iterations()

    if iterations == '':
        iterations = 20

    else:
        iterations = int(iterations)

    if iterations <= 0:
        say_error(1)
        return input_iterations()

    return iterations


def ask_repeat():

    repeat = input('Почати заново симуляцію? (y/n): ')

    if repeat.lower() != 'y' and repeat.lower() != 'n':
        say_error(4)
        return ask_repeat()

    return repeat == 'y'



def ask_continue():

    cycle = True

    while cycle:

        ask = input('Продовжити ітерації? (y/n): ').lower()

        if ask != 'y' and ask != 'n':
            print('Неправильне введення!')

        else:
            cycle = False

    return ask