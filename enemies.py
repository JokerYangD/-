import pygame
import random
from pygame._sprite import Sprite

class enemy(Sprite):
    #单个敌人的类
    def __init__(self , settings , screen):

        super(enemy , self).__init__()
        self.screen = screen
        self.settings = settings

        #加载敌机图像，并获取其rect属性
        self.image = pygame.image.load('images/enemy.png')
        self.rect = self.image.get_rect()

        #每个敌机最初都在屏幕左上角附近
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        #存储每个敌机的准确位置
        self.x = float(self.rect.x)
        #敌机移动速度
        self.enemy_speed = random.randint(2 , 6)
    def update(self , settings , screen):
        #敌机向下移动
        self.rect.y += self.enemy_speed





    def blitme(self):
        #在指定位置绘制敌机
        self.screen.blit(self.image,self.rect)