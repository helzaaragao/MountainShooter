from code.EntityFactory import EntityFactory
from code.Entity import Entity
import pygame
#Movimento do Parallax do Level 1
class Level:
    def __init__(self, window, name, game_mode):
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('Level1Bg'))
        
    def run(self):
        pygame.mixer_music.load(f'./asset/{self.name}.mp3')
        pygame.mixer_music.play(-1)
        #-1 faz a música tocar em loop infinito (repete indefinidamente até você parar manualmente com pygame.mixer.music.stop() ou até o programa fechar)
        clock = pygame.time.Clock()

        while True:
            clock.tick(60) # limita o loop a 60 quadros por segundo
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    SystemError.exit()
            
            pygame.display.flip()

