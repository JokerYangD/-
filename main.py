import pygame
import game_functions as gf
from settings import Settings
from ship import Ship
from pygame._sprite import Group


def run_game():
    #初始化游戏
    pygame.init()
    #加载游戏设置
    ship_setting = Settings()
    screen = pygame.display.set_mode((ship_setting.screen_width, ship_setting.screen_height))
    pygame.display.set_caption(ship_setting.game_name)

    #创建一艘飞船
    ship = Ship(screen)
    #将子弹存储到编组中
    bullets = Group()
    #首次渲染子弹文字
    ship_setting.render_bullet_text()
    #创建一个敌机编组
    eplanes = Group()
    #创建敌机子弹组
    ebullet = Group()
    #循环播放背景音乐
    pygame.mixer.music.play(-1)
    #游戏主循环
    while True:
        #tick控制
        gf.tick_control(ship_setting)
        #监视输入器
        gf.check_events(ship_setting , ship , bullets , ebullet , eplanes)
        if not ship_setting.IsDefeat:
            gf.control_ship(ship_setting , screen , ship , bullets , ebullet , eplanes)
            #每帧有2%的概率尝试随机生成敌机
            gf.spawn_enemy(ship_setting , screen , eplanes)
            #敌机射击
            gf.enemy_shoot(ship_setting , screen , eplanes , ebullet)
            #检查子弹撞击敌机
            gf.check_IsBulleted(ship_setting , bullets , eplanes)
            #检查主角机是否撞到敌机
            gf.check_IsDestory(ship_setting , eplanes , ship , ebullet)
            #检测是否满足杀敌数以添加一枚核弹
            gf.add_bomb(ship_setting)
        else:
            pass
         #刷新屏幕
        gf.update_screen(ship_setting , screen , ship , bullets , eplanes , ebullet)


run_game()