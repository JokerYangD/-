import pygame
from pygame._sprite import Sprite


class eBullet(Sprite):
    def __init__(self, settings, screen , object_type):
        super(eBullet,self).__init__()
        self.screen = screen
        self.settings = settings
        #加载子弹图片并获取其外接矩形
        self.image = pygame.image.load("images/ebullet.png")
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        #子弹参数
        self.speed = settings.ebullet_speed
        #从飞船顶部中心发射
        self.rect.centerx = object_type.rect.centerx
        self.rect.bottom = object_type.rect.bottom
        #初始化y
        self.y = float(self.rect.y)
    def update(self):
        #向下移动子弹
        self.y += self.speed
        #更新子弹位置
        self.rect.y = self.y

    def draw_bullet(self):
        self.screen.blit(self.image,self.rect)