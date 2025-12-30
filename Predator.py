from Cell import Cell
from constants import DEFAULT_PREDATOR_IMAGE, MAX_TIME_TO_FEED, MAX_TIME_TO_REPRODUCE
from Prey import Prey
from BL import is_int

class Predator(Prey):

    def __init__(self, ocean, offset, image=DEFAULT_PREDATOR_IMAGE, time_to_feed=MAX_TIME_TO_FEED):

        super().__init__(ocean, offset, time_to_reproduce=MAX_TIME_TO_REPRODUCE, image=image)

        self.__time_to_feed = time_to_feed


    def __del__(self):
        self.get_ocean().assign_cell_at(self.get_offset(), Cell(self.get_ocean(), self.get_offset()))


    def get_time_to_feed(self):
        return self.__time_to_feed


    def change_time_to_feed(self, num):
        if not is_int(num):
            return None

        self.__time_to_feed += num


    def set_time_to_feed(self, new_time):
        if not is_int(new_time):
            return None

        self.__time_to_feed = new_time


    def reproduce_cell(self, coord):
        self.get_ocean().assign_cell_at(coord, Predator(self.get_ocean(), coord))



    def process(self):

        if self.get_time_to_feed() == 0:
            self.__del__()

        else:

            # якщо координата не знайдена, поверне None, і в переміщенні теж поверне None

            new_coord = self.get_ocean().get_prey_neighbor_coord(self)

            if not new_coord:
                new_coord = self.get_ocean().get_empty_neighbor_coord(self)
                self.change_time_to_feed(-1)

            else:

                self.get_ocean().get_cell_at(new_coord).__del__()
                self.set_time_to_feed(MAX_TIME_TO_FEED)


            self.get_ocean().move_cell_from(self.get_offset(), new_coord, self)


            if self.get_time_to_reproduce() == 0:
                new_coord = self.get_ocean().get_empty_neighbor_coord(self)

                self.reproduce_cell(new_coord)
                self.set_time_to_reproduce(MAX_TIME_TO_REPRODUCE)

            else:
                self.change_time_to_reproduce(-1)