import pygame
class Settings():
    #存储《武装飞船》的所有设置的类
    def __init__(self):
        self.screen_width = 1920
        self.screen_height = 1080
        self.game_name = "武装飞船"
        #初始化混音器
        pygame.mixer.init()
        #加载背景音乐
        pygame.mixer.music.load("sounds/backgroundmusic.mp3")
        pygame.mixer.music.set_volume(0.2)
        #加载即时音效
        self.bullet_sound = pygame.mixer.Sound("sounds/shoot.mp3")
        self.explosion_sound = pygame.mixer.Sound("sounds/explosion.mp3")
        self.game_over_sound = pygame.mixer.Sound("sounds/gameover.mp3")
        self.main_explosion_sound = pygame.mixer.Sound("sounds/main_explosion.mp3")
        self.bomb_sound = pygame.mixer.Sound("sounds/bomb.mp3")
        self.bullet_sound.set_volume(0.3)
        self.explosion_sound.set_volume(0.3)
        self.game_over_sound.set_volume(0.6)
        self.main_explosion_sound.set_volume(0.6)
        self.bomb_sound.set_volume(0.8)
        #帧率限制
        self.tick = 120
        #创建时钟对象
        self.clock = pygame.time.Clock()
        #子弹间隔
        self.bullet_delay = 100
        self.last_bullet_time = 0
        #子弹属性
        self.bullet_speed = 8
        self.ebullet_speed = 4
        #敌机每一帧产生子弹的概率
        self.ebullet_probability = 5
        #限制子弹数量
        self.bullet_allowed = 10
        #主角大招数量
        self.bombs_allowed = 1
        self.ready_bombs = 0
        self.bomb_delay = 1000
        self.last_bomb_time = 0
        #分数显示
        self.score = 0
        #屏幕提示文本
        self.font = pygame.font.SysFont('SimHei' , 32)
        self.font_2 = pygame.font.SysFont('SimHei' , 128)
        #是否失败
        self.IsDefeat = False
        #背景滚动
        self.bg_drop_speed = 2
        self.bg_offset = 0


    def render_bullet_text(self):
        #剩余子弹函数
        text_content = f"剩余子弹：{self.bullet_allowed}"
        text_tick = f"帧数：{int(self.clock.get_fps())}"
        text_score = f"分数：{self.score}"
        text_bombs = f"核弹数：{self.bombs_allowed}"
        text_defeat = f"游戏失败！您的最终分数为{self.score}"
        #渲染文字为surface对象
        self.bullet_text_surface = self.font.render(text_content, True, (255, 255, 255))
        self.tick_text_surface = self.font.render(text_tick, True, (255, 255, 255))
        self.score_text_surface = self.font.render(text_score, True, (255, 255, 255))
        self.defeat_text_surface = self.font_2.render(text_defeat, True, (255, 255, 255))
        self.bombs_text_surface = self.font.render(text_bombs, True, (255, 255, 255))
    def show_bullet_text(self , screen):
        #在屏幕上绘制子弹提示文本
        self.render_bullet_text()
        if hasattr(self, 'bullet_text_surface'):
            screen.blit(self.bullet_text_surface,(50 , 50))
        if hasattr(self, 'tick_text_surface'):
            screen.blit(self.tick_text_surface,(50 , 100))
        if hasattr(self, 'score_text_surface'):
            screen.blit(self.score_text_surface,(50 , 150))
        if hasattr(self, 'bombs_text_surface'):
            screen.blit(self.bombs_text_surface,(50 , 200))
        if self.IsDefeat:
            defeat_rect = self.defeat_text_surface.get_rect()
            defeat_rect.center = (self.screen_width / 2, self.screen_height / 2)
            screen.blit(self.defeat_text_surface , defeat_rect)