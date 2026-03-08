from node import Node

class Graph():

    def __init__(self):
        self.graph = []
        self.diagonal_moves = False

    '''
    Initialise le graphe avec sa taille en longueur et largeur, les tuiles qui le composera, et un dictionnaire des couts 
    pour chaque tuile.
    :param w taille en longueur
    :param h taille en haiteur
    :param map carte sur laquelle on fera les algorithmes
    :param costs dictionnaire des couts pour chaque type de tuile
    '''
    def set_graph(self, w, h, map, costs):
        self.graph = []

        for i in range(w):
            self.graph.append([])
            for j in range(h):
                node = Node(i, j)
                cost = costs[map[i][j]]
                node.weight = cost
                self.graph[i].append(node)

        if (self.diagonal_moves):
            moves = [(-1, 0), (1, 0), (0, 1), (0, -1), (-1, -1), (1, -1), (1, 1), (1, -1)]
        else:
            moves = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        for i in range(w):
            for j in range(h):
                for dir in moves:
                    neighbor = (i + dir[0], j + dir[1])

                    if (neighbor[0] >= 0 and neighbor[0] < w and
                        neighbor[1] >= 0 and neighbor[1] < h):
                        self.graph[i][j].surroundings.append(self.graph[neighbor[0]][neighbor[1]])

    '''
    Lance l'algorithme de A-Star pour trouver le plus court chemin entre deux points.
    :param start_point point de départ
    :param end_point point d'arrivée
    '''
    def astar(self, start_point, end_point):
        queue = [start_point]
        run = True

        while run:
            for point in queue:
                if (point == end_point):
                    run = False

            other_queue = []
            if (len(queue) == 0):
                return []

            #print(queue)
            head = self.graph[queue[0][0]][queue[0][1]]
            for node in head.surroundings:
                if not node.visited:
                    if (node.g == 0):
                        node.has_parent = True
                        node.parent_node = head

                        node.g = head.g + node.weight * node.get_g_factor(head)
                        node.calculate_h(end_point)
                        node.f = node.g + node.h
                        other_queue.append((node.x, node.y))

                    else:
                        new_g = head.g + node.weight
                        if (new_g < node.g):
                            node.g = new_g
                            node.f = new_g + node.h
                            node.parent_node = head

            head.visited = True
            queue.pop(0)
            queue = self.merge_queues(other_queue, queue)

        return self.return_path(end_point)

    '''
    Range une liste de node non triée dans une liste déjà triée. La liste finale sont triées selon le paramètre F des nodes qu'elle contient
    par ordre croissant
    :param unsorted liste non triée
    :param sorter liste triée
    :return La liste fusionée triée
    '''
    def merge_queues(self, unsorted, sorted):
        sorted += unsorted
        sorted.sort(key=lambda n: self.graph[n[0]][n[1]].f)
        return sorted

    '''
    Renvoie le chemin le qui a été trouvé par A-Star. A partir de la node de fin, on remonte avec la node parent de chaque node,
    jusqu'à trouver la node de départ (qui n'a pas de parent).
    :param pos position de la node de fin
    :return Liste des positions du chemin trouvé
    '''
    def return_path(self, pos):
        list = [pos]
        node = self.graph[pos[0]][pos[1]]
        while node.has_parent:
            n = node.parent_node
            pos = (n.x, n.y)
            list.append(pos)
            node = self.graph[pos[0]][pos[1]]
        return list
