from BL import is_int
from constants import DEFAULT_PREY_IMAGE, MAX_TIME_TO_REPRODUCE, MAX_TIME_TO_BREATHE
from Cell import Cell

class Prey(Cell):

    def __init__(self, ocean, offset, image=DEFAULT_PREY_IMAGE, time_to_reproduce=MAX_TIME_TO_REPRODUCE,
                 time_to_breathe=MAX_TIME_TO_BREATHE):

        super().__init__(ocean, offset, image=image)

        self.__time_to_reproduce = time_to_reproduce

        # Дихання додано, щоб коли стаэ дуже багато риби і вони не можуть рухатися,
        # вони почали помирати від нестачі кисню
        self.__time_to_breathe = time_to_breathe


    def get_time_to_reproduce(self):
        return self.__time_to_reproduce


    def get_time_to_breathe(self):
        return self.__time_to_breathe


    def change_time_to_reproduce(self, num):
        if not is_int(num):
            return None

        self.__time_to_reproduce += num


    def change_time_to_breathe(self, num):
        if not is_int(num):
            return None

        self.__time_to_breathe += num



    def set_time_to_reproduce(self, new_time):
        if not is_int(new_time):
            return None

        self.__time_to_reproduce = new_time


    def set_time_to_breathe(self, new_time):
        if not is_int(new_time):
            return None

        self.__time_to_breathe = new_time




    def __del__(self):
        self.get_ocean().assign_cell_at(self.get_offset(), Cell(self.get_ocean(), self.get_offset()))



    def reproduce_cell(self, coord):
        self.get_ocean().assign_cell_at(coord, Prey(self.get_ocean(), coord))





    def process(self):

        if self.get_time_to_breathe() == 0:
            self.__del__()

        else:

            # якщо координата не знайдена, поверне None, і в переміщенні теж поверне None

            new_coord = self.get_ocean().get_empty_neighbor_coord(self)

            moved = self.get_ocean().move_cell_from(self.get_offset(), new_coord, self)

            if moved == False:
                self.change_time_to_breathe(-1)

            else:
                self.set_time_to_breathe(MAX_TIME_TO_BREATHE)



            if self.get_time_to_reproduce() == 0:
                new_coord = self.get_ocean().get_empty_neighbor_coord(self)

                self.reproduce_cell(new_coord)
                self.set_time_to_reproduce(MAX_TIME_TO_REPRODUCE)

            else:
                self.change_time_to_reproduce(-1)