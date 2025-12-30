from Prey import Prey
from Predator import  Predator
from OceanForCell import OceanForCell
from UI import input_iterations, ask_continue
import time

class Ocean:

    def __init__(self, num_prey, num_predators, num_obstacles, num_rows, num_columns):

        self.__amount_prey = num_prey
        self.__amount_predators = num_predators
        self.__amount_obstacles = num_obstacles

        self.__num_rows = num_rows
        self.__num_columns = num_columns


        self.__ocean_cells = OceanForCell(num_prey, num_predators, num_obstacles, num_rows, num_columns)


    def get_num_prey(self):
        return self.__amount_prey


    def get_num_predators(self):
        return self.__amount_predators


    def get_num_obstacles(self):
        return self.__amount_obstacles


    def get_cells(self):
        return self.__ocean_cells.get_cells()


    def get_num_rows(self):
        return self.__num_rows


    def get_num_columns(self):
        return self.__num_columns



    def get_current_num_prey(self):
        current_num_prey = 0

        for i in range(len(self.get_cells())):
            for j in range(len(self.get_cells()[i])):
                if isinstance(self.get_cells()[i][j], Prey) and not isinstance(self.get_cells()[i][j], Predator):
                    current_num_prey += 1

        return current_num_prey


    def get_current_num_predator(self):
        current_num_predator = 0

        for i in range(len(self.get_cells())):
            for j in range(len(self.get_cells()[i])):
                if isinstance(self.get_cells()[i][j], Predator):
                    current_num_predator += 1

        return current_num_predator


    def fill_ocean(self):
        self.__ocean_cells.fill_ocean()



    def display_border(self):
        print('=' * self.get_num_columns())

    def display_stats(self, iteration):
        print(f'Перешкод: {self.get_num_obstacles()}; Здобичі: {self.get_current_num_prey()};'
              f' Хижаків: {self.get_current_num_predator()}; Номер ітерації: {iteration}')


    def display_cells(self):

        for group in self.get_cells():
            for cell in group:
                print(cell, end='')

            print()



    def run(self):

        cycle_run = True
        finish = False
        count_iterations = 1

        while cycle_run:
            iterations = input_iterations()


            if iterations:
                self.display_border()

                for i_iterations in range(iterations):


                    self.display_stats(count_iterations)
                    self.display_border()
                    self.display_cells()
                    self.display_border()

                    if self.get_current_num_prey() == 0 or self.get_current_num_predator() == 0:
                        finish = True
                        break


                    # цикл дії клітин
                    for row in range(len(self.get_cells())):
                        for column in range(len(self.get_cells()[row])):
                            if self.get_cells()[row][column].get_state_processed() == True:
                                continue

                            # позначення вже відпрацьованих клітин, щоб клітина не рухалась більше 1 разу
                            self.get_cells()[row][column].set_processed(True)

                            self.get_cells()[row][column].process()



                    time.sleep(0.1)

                    # цикл для зняття відпрацьованої позначки
                    for row in range(len(self.get_cells())):
                        for column in range(len(self.get_cells()[row])):
                            self.get_cells()[row][column].set_processed(False)

                    count_iterations += 1


                if not finish:
                    continue_iterations = ask_continue()

                    if continue_iterations == 'n':
                        cycle_run = False

                else:
                    cycle_run = False