from UI import get_every_input_info, ask_repeat, say_message
from Ocean import Ocean
def main():

    cycle_main = True
    say_message(1)
    while cycle_main:

        num_prey, num_predators, num_obstacles, num_rows, num_columns = get_every_input_info()
        ocean = Ocean(num_prey, num_predators, num_obstacles, num_rows, num_columns)

        ocean.fill_ocean()

        ocean.run()

        repeat = ask_repeat()

        if not repeat:
            cycle_main = False


main()