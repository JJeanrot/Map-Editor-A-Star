import pygame as pg
import random
from graphe import Graph
from button import *

buttons = []

NB_TILES = 5

plain_cost = 2      # 0
road_cost = 1       # 1
forest_cost = 4     # 2
mountain_cost = 10   # 3
lake_cost = 20       # 4

tile_costs = {0: plain_cost, 1: road_cost, 2: forest_cost, 3: mountain_cost, 4: lake_cost}

plain_texture = 0
road_texture = 0
forest_texture = 0
mountain_texture = 0
lake_texture = 0

map = [[]]
graph = Graph()

start_point = (-1, -1)
end_point = (-1, -1)
highlighted_path = []

zoom_scale = 3
map_width = 5
map_height = 5

'''
Initialise tous les boutons utilisables pour l'interface.
'''
def init_buttons():
    add_width_button = Button(1010, 56, 50, 50, add_width)
    supp_width_button = Button(1210, 56, 50, 50, supp_width)
    add_height_button = Button(1010, 120, 50, 50, add_height)
    supp_height_button = Button(1210, 120, 50, 50, supp_height)
    diagonal_button = Button(1180, 400, 50, 50, set_diagonals)
    random_button = Button(1050, 530, 170, 50, randomize_map)
    set_start_button = Button(1050, 600, 70, 50, set_start)
    set_end_button = Button(1150, 600, 70, 50, set_end)
    astar_button = Button(1050, 660, 170, 50, launch_astar)

    add_width_button.set_text("+")
    add_height_button.set_text("+")
    supp_width_button.set_text("-")
    supp_height_button.set_text("-")

    set_start_button.set_font(main_font)
    set_start_button.set_text("Start")
    set_end_button.set_font(main_font)
    set_end_button.set_text("End")
    astar_button.set_font(main_font)
    astar_button.set_text("A Star")
    random_button.set_font(main_font)
    random_button.set_text("Random")

    buttons.append(add_width_button)
    buttons.append(supp_width_button)
    buttons.append(add_height_button)
    buttons.append(supp_height_button)
    buttons.append(diagonal_button)
    buttons.append(set_start_button)
    buttons.append(set_end_button)
    buttons.append(astar_button)
    buttons.append(random_button)


'''
Ajoute 1 à la longeur de la carte.
'''
def add_width():
    change_map_size(-1, 1)
    resize_map(map_width, map_height)


'''
Supprime 1 à la longeur de la carte.
'''
def supp_width():
    change_map_size(-1, -1)
    resize_map(map_width, map_height)


'''
Ajoute 1 à la hauteur de la carte.
'''
def add_height():
    change_map_size(1, 1)
    resize_map(map_width, map_height)


'''
Supprime 1 à la hauteur de la carte.
'''
def supp_height():
    change_map_size(1, -1)
    resize_map(map_width, map_height)


'''
Change le statut diagonal_moves du graphe. Si cet attribut est True, chaque node du graphe aura comme voisin, non seulement
les nodes voisines orthogonalement, mais aussi celles voisines diagonalement. 
'''
def set_diagonals():
    graph.diagonal_moves = not graph.diagonal_moves

'''
Permet de pouvoir sélectionner le point de départ (en bleu).
'''
def set_start():
    global selected_tileset
    selected_tileset = -1

'''
Permet de pouvoir sélectionner le point d'arrivée (en rose).
'''
def set_end():
    global selected_tileset
    selected_tileset = -2


'''
Met à jour le graphe avec tous ses paramètres, puis lance l'alogithme A-Star. Si un des deux point n'est pas valide, 
Aucun chemin ne sera retourné.
'''
def launch_astar():
    global highlighted_path
    graph.set_graph(map_width, map_height, map, tile_costs)
    highlighted_path = graph.astar(start_point, end_point)


'''
Charge dans les variables globales correspondantes les images des tuiles.
'''
def load_textures():
    global plain_texture
    global road_texture
    global forest_texture
    global mountain_texture
    global lake_texture

    plain_texture = pg.image.load("../assets/plain.png")
    road_texture = pg.image.load("../assets/road.png")
    forest_texture = pg.image.load("../assets/forest.png")
    mountain_texture = pg.image.load("../assets/mountain.png")
    lake_texture = pg.image.load("../assets/lake.png")


'''
Charge et ajuste la taille de chaque image en fonction du zoom.
'''
def set_textures():
    global plain_texture
    global road_texture
    global forest_texture
    global mountain_texture
    global lake_texture

    load_textures()

    plain_texture = pg.transform.scale_by(plain_texture, zoom_scale)
    road_texture = pg.transform.scale_by(road_texture, zoom_scale)
    forest_texture = pg.transform.scale_by(forest_texture, zoom_scale)
    mountain_texture = pg.transform.scale_by(mountain_texture, zoom_scale)
    lake_texture = pg.transform.scale_by(lake_texture, zoom_scale)


'''
Dessine la partie droite de l'écran qui correspond à l'interface
:param surface surface pygame
'''
def draw_ui(surface):
    global plain_texture
    global road_texture
    global forest_texture
    global mountain_texture
    global lake_texture

    r = pg.rect.Rect(1000, 0, 280, 720)
    pg.draw.rect(surface, (150, 150, 150), r)

    draw_selection_rect(surface)

    load_textures()

    # draw the tileset to select

    plain_texture = pg.transform.scale_by(plain_texture, 2)
    road_texture = pg.transform.scale_by(road_texture, 2)
    forest_texture = pg.transform.scale_by(forest_texture, 2)
    mountain_texture = pg.transform.scale_by(mountain_texture, 2)
    lake_texture = pg.transform.scale_by(lake_texture, 2)

    surface.blit(plain_texture, (1064, 192))
    surface.blit(road_texture, (1064, 256))
    surface.blit(forest_texture, (1064, 320))
    surface.blit(mountain_texture, (1064, 384))
    surface.blit(lake_texture, (1064, 448))

    plain_texture = pg.transform.scale_by(plain_texture, zoom_scale)
    road_texture = pg.transform.scale_by(road_texture, zoom_scale)
    forest_texture = pg.transform.scale_by(forest_texture, zoom_scale)
    mountain_texture = pg.transform.scale_by(mountain_texture, zoom_scale)
    lake_texture = pg.transform.scale_by(lake_texture, zoom_scale)

    draw_parameters(surface)
    draw_buttons(surface)


'''
Dessine un encadré rouge sur la tuile sélectionnée dans l'interface.
:param surface surface pygame
'''
def draw_selection_rect(surface):
    match selected_tileset:
        case 0:
            selection_rect.topleft = (1064 - 3, 192 - 3)
        case 1:
            selection_rect.topleft = (1064 - 3, 256 - 3)
        case 2:
            selection_rect.topleft = (1064 - 3, 320 - 3)
        case 3:
            selection_rect.topleft = (1064 - 3, 384 - 3)
        case 4:
            selection_rect.topleft = (1064 - 3, 446 - 3)

    pg.draw.rect(surface, (255, 0, 0), selection_rect)


'''
Affiche les paramètres de la longueur (width), la hauteur (height), et l'état des diagonales.
:param surface surface pygame
'''
def draw_parameters(surface):
    img = main_font.render('Width : ' + str(map_width), True, (0, 0, 0))
    surface.blit(img, (1070, 64))
    img = main_font.render('Height : ' + str(map_height), True, (0, 0, 0))
    surface.blit(img, (1070, 128))
    img = small_font.render('Diagonals : ' + str(graph.diagonal_moves), True, (0, 0, 0))
    surface.blit(img, (1140, 368))


'''
Dessine tous les boutons.
:param surface surface pygame
'''
def draw_buttons(surface):
    for button in buttons:
        button.draw(surface)


'''
Dessine la carte. 
:param surface surface pygame
'''
def draw_map(surface):
    global map
    global zoom_scale

    set_textures()

    for i in range(len(map)):
        for j in range(len(map[0])):
            draw_tile(surface, i*32*zoom_scale, j*32*zoom_scale, map[i][j])


'''
Dessine la tuile passée en paramètre
:param surface surface pygame
:param x coordonée x de la tuile
:param y coordonnée y de la tuile
:param tile id de l'image de la tuile à dessiner
'''
def draw_tile(surface, x, y, tile):
    global zoom_scale

    r = pg.rect.Rect(x, y, 32*zoom_scale, 32*zoom_scale)

    if (tile == 0):
        #pg.draw.rect(surface, (0, 255, 0), r)
        surface.blit(plain_texture, (x, y))
    elif (tile == 1):
        #pg.draw.rect(surface, (200, 170, 50), r)
        surface.blit(road_texture, (x, y))
    elif (tile == 2):
        #pg.draw.rect(surface, (0, 150, 0), r)
        surface.blit(forest_texture, (x, y))
    elif (tile == 3):
        #pg.draw.rect(surface, (200, 50, 10), r)
        surface.blit(mountain_texture, (x, y))
    elif (tile == 4):
        #pg.draw.rect(surface, (0, 100, 255), r)
        surface.blit(lake_texture, (x, y))


'''
Dessine par le biais de ronds rouges le chemin trouvé par A-Star.
:param surface surface pygame
'''
def draw_highlighted_path(surface):
    circle_size = 8 * zoom_scale

    for x, y in highlighted_path:
        pos = (
            x * 32 * zoom_scale + 16 * zoom_scale,
            y * 32 * zoom_scale + 16 * zoom_scale
        )
        pg.draw.circle(surface, (255, 0, 0), pos, circle_size)


'''
Dessine le point de départ (bleu) et le point d'arrivée (rose) si ils sont définis.
:param surface surface pygame
'''
def draw_start_end_point(surface):
    circle_size = 10 * zoom_scale

    pos = (
        start_point[0] * 32 * zoom_scale + 16 * zoom_scale,
        start_point[1] * 32 * zoom_scale + 16 * zoom_scale
    )
    pg.draw.circle(surface, (0, 0, 255), pos, circle_size)

    pos = (
        end_point[0] * 32 * zoom_scale + 16 * zoom_scale,
        end_point[1] * 32 * zoom_scale + 16 * zoom_scale
    )
    pg.draw.circle(surface, (255, 0, 255), pos, circle_size)


'''
Gère le clique gauche de la souris
:param position poistion de la souris à cet instant
'''
def left_click(position):
    click_tiles_ui(position)
    if (selected_tileset >= 0):
        click_tiles(position)
    else:
        set_start_end(position)

    click_buttons(position)


'''
Sélectionne une tuile à placer dans l'interface si la srouris se trouve eu bon endroit.
:param position poistion de la souris à cet instant
'''
def click_tiles_ui(position):
    global selected_tileset

    if 1064 <= position[0] <= 1128:
        if (192 <= position[1] <= 256):
            selected_tileset = 0
        elif (256 <= position[1] <= 320):
            selected_tileset = 1
        elif (320 <= position[1] <= 384):
            selected_tileset = 2
        elif (384 <= position[1] <= 448):
            selected_tileset = 3
        elif (448 <= position[1] <= 512):
            selected_tileset = 4


'''
Change une tuile de la carte par une tuile préalablement sélectionnée.
:param position poistion de la souris à cet instant
'''
def click_tiles(position):
    global map
    global selected_tileset
    print(selected_tileset)
    if (position[0] < len(map) * 32 * zoom_scale and position[1] < len(map[0]) * 32 * zoom_scale):
        x = int(position[0] // (32 * zoom_scale))
        y = int(position[1] // (32 * zoom_scale))
        map[x][y] = selected_tileset


'''
Place le point de départ ou le point d'arrivée sur la carte.
:param position poistion de la souris à cet instant
'''
def set_start_end(position):
    global start_point
    global end_point

    if not (position[0] < len(map) * 32 * zoom_scale and position[1] < len(map[0]) * 32 * zoom_scale):
        return

    x = int(position[0] // (32 * zoom_scale))
    y = int(position[1] // (32 * zoom_scale))

    if (selected_tileset == -1):
        start_point = (x, y)
    else:
        end_point = (x, y)


'''
Regarde si un bouton est cliqué. Si il l'est, on exécute sa fonction associée.
:param position poistion de la souris à cet instant
'''
def click_buttons(position):
    for button in buttons:
        if (button.click(position)):
            button.func()


'''
Réinitialise la carte avec des 0 (herbe)
:param x nouvelle longueur de la carte
:param y nouvelle hauteur de la carte
'''
def resize_map(x, y):
    global map
    map = [[0 for i in range(y)] for j in range(x)]


'''
Applique des tuiles sur la carte de façon aléatoire
'''
def randomize_map():
    global map
    for i in range(len(map)):
        for j in range(len(map[0])):
            tile = int(random.random() * NB_TILES)
            map[i][j] = tile


'''
Change la taille de la carte. Fonction à prioriser par rapport à resize_map.
:param direction -1 si on modifie la longueur, 1 si on modifie la hauteur
:param change -1 si on retire une ligne, 1 si on en ajoute
'''
def change_map_size(direction, change):
    global map_width
    global map_height

    if (direction == -1):
        map_width += change
    elif (direction == 1):
        map_height += change
    else:
        return -1

    resize_map(map_width, map_height)
    update_zoom_scale()


'''
Met à jour le zoom de la carte. Il se met à jour seulement si la carte déborderais en dehors de l'écran, ou sur l'interface.
'''
def update_zoom_scale():
    global map
    global zoom_scale

    oob_width = map_width * 32 * zoom_scale - 1000
    oob_height = map_height * 32 * zoom_scale - 720

    while (oob_height > 0 or oob_width > 0):
        zoom_scale -= 0.01
        oob_width = map_width * 32 * zoom_scale - 1000
        oob_height = map_height * 32 * zoom_scale - 720

    set_textures()


surface = pg.display.set_mode((1280, 720))
set_textures()

run = True

selected_tileset = 0
selection_rect = pg.Rect(0, 0, 70, 70)

resize_map(map_width, map_height)
init_buttons()

while run:
    for e in pg.event.get():
        if (e.type == pg.QUIT):
            run = False

        if (e.type == pg.MOUSEBUTTONDOWN):
            if (e.button == 1): # left click
                left_click(pg.mouse.get_pos())

        elif (e.type == pg.KEYDOWN):
            if (e.key == pg.K_r):
                randomize_map()

            elif (e.key == pg.K_d):
                graph.diagonal_moves = not graph.diagonal_moves
            elif (e.key == pg.K_a):
                graph.set_graph(map_width, map_height, map, tile_costs)
                highlighted_path = graph.astar(start_point, end_point)
            elif (e.key == pg.K_KP_PLUS):
                change_map_size(-1, 1)
            elif (e.key == pg.K_KP_MINUS):
                change_map_size(-1, -1)
            elif (e.key == pg.K_w):
                change_map_size(1, 1)
            elif (e.key == pg.K_x):
                change_map_size(1, -1)

    surface.fill((0, 0, 0))

    draw_ui(surface)
    draw_map(surface)
    draw_highlighted_path(surface)
    draw_start_end_point(surface)

    pg.display.flip()
