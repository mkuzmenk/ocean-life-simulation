from random import randint

from BL import create_matrix, is_int
from Cell import Cell
from Coordinate import Coordinate
from Obstacle import  Obstacle
from Prey import Prey
from Predator import  Predator
from constants import DEFAULT_CELL_IMAGE, DEFAULT_PREY_IMAGE

class OceanForCell:     # матриця клітин з діями

    def __init__(self, num_prey, num_predators, num_obstacles, num_rows, num_columns):

        self.__amount_prey = num_prey
        self.__amount_predators = num_predators
        self.__amount_obstacles = num_obstacles

        self.__num_rows = num_rows
        self.__num_columns = num_columns

        self.__cells = create_matrix(self.get_num_rows(), self.get_num_columns())

    def get_num_prey(self):
        return self.__amount_prey

    def get_num_predators(self):
        return self.__amount_predators

    def get_num_obstacles(self):
        return self.__amount_obstacles

    def get_cells(self):
        return self.__cells

    def get_num_rows(self):
        return self.__num_rows

    def get_num_columns(self):
        return self.__num_columns


    def get_cell_at(self, coord):
        return self.get_cells()[coord.get_x()][coord.get_y()]



    def add_obstacles(self):

        if is_int(self.get_num_obstacles()):
            if self.get_num_obstacles() > 0:

                count_obstacles = 0

                while count_obstacles < self.get_num_obstacles():

                    random_x = randint(0, len(self.get_cells()) - 1)
                    random_y = randint(0, len(self.get_cells()[random_x]) - 1)

                    cell = self.get_cells()[random_x][random_y]

                    if cell != None:
                        continue

                    obstacle = Obstacle(self, Coordinate(random_x, random_y))
                    self.get_cells()[random_x][random_y] = obstacle

                    count_obstacles += 1

    def add_predators(self):

        if is_int(self.get_num_predators()):
            if self.get_num_predators() > 0:

                count_predators = 0

                while count_predators < self.get_num_predators():

                    random_x = randint(0, len(self.get_cells()) - 1)
                    random_y = randint(0, len(self.get_cells()[random_x]) - 1)

                    cell = self.get_cells()[random_x][random_y]

                    if cell != None:
                        continue

                    predator = Predator(self, Coordinate(random_x, random_y))
                    self.get_cells()[random_x][random_y] = predator

                    count_predators += 1



    def add_prey(self):

        if is_int(self.get_num_prey()):
            if self.get_num_prey() > 0:

                count_prey = 0

                while count_prey < self.get_num_prey():

                    random_x = randint(0, len(self.get_cells()) - 1)
                    random_y = randint(0, len(self.get_cells()[0]) - 1)

                    cell = self.get_cells()[random_x][random_y]

                    if cell != None:
                        continue

                    prey = Prey(self, Coordinate(random_x, random_y))
                    self.get_cells()[random_x][random_y] = prey

                    count_prey += 1

    def add_empty_cells(self):
        for i in range(len(self.get_cells())):

            for j in range(len(self.get_cells()[i])):

                if self.get_cells()[i][j] == None:
                    self.get_cells()[i][j] = Cell(self, Coordinate(i, j))


    def fill_ocean(self):
        self.add_obstacles()
        self.add_prey()
        self.add_predators()
        self.add_empty_cells()





    def get_east_neighbor(self, cell):

        offset = cell.get_offset()

        east_coord_x = offset.get_x() + 1
        east_coord_y = offset.get_y()

        if east_coord_x >= self.get_num_rows():
            return None

        east_neighbor = self.get_cell_at(Coordinate(east_coord_x, east_coord_y))

        return east_neighbor


    def get_south_neighbor(self, cell):

        offset = cell.get_offset()

        south_coord_x = offset.get_x()
        south_coord_y = offset.get_y() + 1

        if south_coord_y >= self.get_num_columns():
            return None

        south_neighbor = self.get_cell_at(Coordinate(south_coord_x, south_coord_y))

        return south_neighbor


    def get_west_neighbor(self, cell):

        offset = cell.get_offset()

        west_coord_x = offset.get_x() - 1
        west_coord_y = offset.get_y()

        if west_coord_x < 0:
            return None

        west_neighbor = self.get_cell_at(Coordinate(west_coord_x, west_coord_y))

        return west_neighbor


    def get_north_neighbor(self, cell):

        offset = cell.get_offset()

        north_coord_x = offset.get_x()
        north_coord_y = offset.get_y() - 1

        if north_coord_y < 0:
            return None

        north_neighbor = self.get_cell_at(Coordinate(north_coord_x, north_coord_y))

        return north_neighbor



    def get_neighbors(self, cell):      # загальна функція находлення сусідів (повертає сусідів, що існують)

        north = self.get_north_neighbor(cell)
        east = self.get_east_neighbor(cell)
        south = self.get_south_neighbor(cell)
        west = self.get_west_neighbor(cell)

        neighbors = [north, east, south, west]

        real_neighbors = []

        for neighbor in neighbors:
            if neighbor != None:
                real_neighbors.append(neighbor)

        return real_neighbors


    def get_neighbor_with_image(self, cell, image):
        neighbors = self.get_neighbors(cell)

        neighbors_with_image = []

        for neighbor in neighbors:
            if neighbor.get_image() == image:
                neighbors_with_image.append(neighbor)

        if not neighbors_with_image:
            return None

        random_neighbor_with_image = neighbors_with_image[randint(0, len(neighbors_with_image) - 1)]

        return random_neighbor_with_image




    def get_empty_neighbor_coord(self, cell):

        empty_neighbor = self.get_neighbor_with_image(cell, DEFAULT_CELL_IMAGE)

        if not empty_neighbor:
            return None

        return empty_neighbor.get_offset()


    def get_prey_neighbor_coord(self, cell):

        prey_neighbor = self.get_neighbor_with_image(cell, DEFAULT_PREY_IMAGE)

        if not prey_neighbor:
            return None

        return prey_neighbor.get_offset()


    def assign_cell_at(self, coord, cell):

        if coord == None:
            return None

        new_x = coord.get_x()
        new_y = coord.get_y()


        cell.set_offset(Coordinate(new_x, new_y))
        self.get_cells()[new_x][new_y] = cell


    def move_cell_from(self, from_offset, to_coord, cell):

        if to_coord == None:
            return False

        self.assign_cell_at(to_coord, cell)


        # створює пусту клітину після переміщення минулої

        old_x = from_offset.get_x()
        old_y = from_offset.get_y()

        self.get_cells()[old_x][old_y] = Cell(self, from_offset)

        return True


