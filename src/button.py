import pygame as pg

pg.init()

small_font = pg.font.SysFont(None, 24)
main_font = pg.font.SysFont(None, 36)
big_font = pg.font.SysFont(None, 80)

class Button():

    def __init__(self, x, y, w, h, func):
        self.x = x
        self.y = y
        self.width = w
        self.height = h

        self.inner_color = (200, 200, 200)
        self.outer_color = (0, 0, 0)
        self.thickness = 2

        self.func = func
        self.text = ""
        self.font = big_font

    '''
    Dessine le bouton et son éventuel texte sur la surface passée en paramètre.
    :param surface surface pygame
    '''
    def draw(self, surface):
        inner = pg.Rect(self.x, self.y, self.width, self.height)
        pg.draw.rect(surface, self.outer_color, inner)

        outer = pg.Rect(self.x + self.thickness, self.y + self.thickness, self.width - self.thickness * 2, self.height - self.thickness * 2)
        pg.draw.rect(surface, self.inner_color, outer)

        img = self.font.render(self.text, True, (0, 0, 0))
        surface.blit(img, (self.x + 10, self.y))

    '''
    Renvoie vrai si le bouton est cliqué, faux sinon.
    :param mouse_pos position de la souris
    '''
    def click(self, mouse_pos):
        return mouse_pos[0] >= self.x and mouse_pos[0] <= self.x + self.width and \
               mouse_pos[1] >= self.y and mouse_pos[1] <= self.y + self.height

    '''
    Affecte le text en paramètre à l'attribu du même nom
    '''
    def set_text(self, text):
        self.text = text

    '''
    Affecte le font en paramètre à l'attribu du même nom
    '''
    def set_font(self, font):
        self.font = font
