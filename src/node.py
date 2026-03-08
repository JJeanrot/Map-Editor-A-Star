from math import sqrt

class Node():

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.visited = False

        self.g = 0
        self.h = 0
        self.f = 0
        self.weight = 1

        self.has_parent = False
        self.parent_node = (-1, -1)
        self.surroundings = []

    '''
    Calcule le paramètre H de la node, c'est à dire la distance à vol d'oiseau entre celle-ci et la node finale.
    :param end_point 
    '''
    def calculate_h(self, end_point):
        self.h = sqrt((self.x - end_point[0]) ** 2 + (self.y - end_point[1]) ** 2)

    '''
    Renvoie un coefficient à appliquer lors ud calcul du paramètre G de la node. Ce coefficient est égal à 1 si c'est un dépacement
    orthogonal ou sqrt(2) pour un déplacement diagonal. C'est important car les déplacements en diagonals sont plus long
    donc devvraient être plus couteux.
    :return 1 ou 1.4 selon un déplacement respectivement orthogonal ou diagonal
    '''
    def get_g_factor(self, node):
        return sqrt((self.x - node.x) ** 2 + (self.y - node.y) ** 2)
