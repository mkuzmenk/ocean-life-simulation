from constants import DEFAULT_OBSTACLE_IMAGE
from Cell import Cell

class Obstacle(Cell):

    def __init__(self, ocean, offset, image=DEFAULT_OBSTACLE_IMAGE):

        super().__init__(ocean, offset, image=image)