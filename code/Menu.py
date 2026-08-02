import pygame

from pygame import Surface, Rect
from pygame.font import Font
from code.Const import WIN_WIDTH, COLOR_ORANGE, COLOR_WHITE, MENU_OPTION, COLOR_YELLOW


class Menu: 
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./assets/MenuBg.png').convert_alpha() #object for representing images
        self.rect = self.surf.get_rect(left=0, top=0) #desenhar no retangulo
    def run (self): 
        #antes do loop, a música
        menu_option = 0
        pygame.mixer_music.load('./assets/Menu.mp3')
        pygame.mixer_music.play(-1) #tocando infinitamente
        while True: 
            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(50, "Mountain", COLOR_ORANGE, ((WIN_WIDTH/2), 70))
            self.menu_text(50, "Shooter", COLOR_ORANGE, ((WIN_WIDTH/2), 120))

            for i in range(len(MENU_OPTION)): 
                if i == menu_option: 
                    self.menu_text(20, MENU_OPTION[i], COLOR_YELLOW, ((WIN_WIDTH/2), 200 + 25 * i))
                else:
                    self.menu_text(20, MENU_OPTION[i], COLOR_WHITE, ((WIN_WIDTH/2), 200 + 25 * i))
                    
            pygame.display.flip() #mostrar na tela do usuário
            
            # check for all events 
            for event in pygame.event.get():
                # if event is 256 is quit
                if event.type == pygame.QUIT:
                    pygame.quit() #close window
                    quit() #end pygame
                if event.type == pygame.KEYDOWN:
                    #descendo ou subindo com teclado
                    if event.key == pygame.K_DOWN: #descendo
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option +=1
                        else: 
                            menu_option = 0
                    if event.key == pygame.K_UP: #subindo
                        if menu_option > 0:
                            menu_option -=1
                        else: 
                            menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN: #ENTER
                        return MENU_OPTION[menu_option]
            
            
    def menu_text(self, text_size:int, text: str, text_color: tuple, text_center_pos:tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)