import pygame 

from code.Menu import Menu
from code.Const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTION
from code.Level import Level

class Game:

    def __init__(self):
        pygame.init()
        #initialize a window or screen for display
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))

    def run (self): 

        while True: 
            menu = Menu(self.window)
            menu_return = menu.run()
            if menu_return in [MENU_OPTION[0], MENU_OPTION[1], MENU_OPTION[2]]: #se for 0-2 opção chama o primeiro level, apenas vai mudar os parametros do que armazena no game
                level = Level(self.window, 'Level1', menu_return) #inicializei 
                level_return = level.run() #manda rodar
            #EXIT 
            elif menu_return == MENU_OPTION[4]:
                pygame.quit() #close window
                quit() # end pygame
            else:
                pass
              

            
           
       
    
