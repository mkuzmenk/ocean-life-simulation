from constants import DEFAULT_CELL_IMAGE
from Coordinate import Coordinate

class Cell:

    def __init__(self, ocean, offset, image=DEFAULT_CELL_IMAGE):

        self.__offset = offset
        self.__image = image
        self.__ocean = ocean
        self.__processed = False


    def __str__(self):
        return self.get_image()

    def get_offset(self):
        return self.__offset


    def get_ocean(self):
        return self.__ocean


    def set_offset(self, new_offset):

        if isinstance(new_offset, Coordinate):
            self.__offset = new_offset

        else:
            return None



    def set_processed(self, state):
        if not isinstance(state, bool):
            return None

        self.__processed = state


    def get_state_processed(self):
        return self.__processed


    def get_image(self):
        return self.__image


    def process(self):
        pass