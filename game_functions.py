import pygame
import sys
import random
from bullet import Bullet
from e_bullet import eBullet
from enemies import enemy

background = pygame.image.load('images/background.png')

def check_events(settings , ship , bullets , eBullet , enemies):
    #响应输入器
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            #若游戏已失败，并且按下了R键
            if settings.IsDefeat and event.key == pygame.K_r:
                reset_game(settings , ship , bullets , eBullet , enemies)


def update_screen(settings , screen , ship , bullets , enemies , e_bullets):
    #先画背景
    screen_drop(settings , screen)
    #再画飞船
    ship.blitme()
    #再画子弹
    bullets.draw(screen)
    bullets.update()
    #画出显示文本
    settings.show_bullet_text(screen)
    #绘制敌机编组
    enemies.draw(screen)
    #敌机移动
    enemies.update(settings , screen)
    #画出敌机子弹
    e_bullets.draw(screen)
    e_bullets.update()
    #刷新屏幕
    pygame.display.flip()
    #子弹回收
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
            settings.bullet_allowed += 1
    #敌机回收
    for eplanes in enemies.copy():
        if eplanes.rect.top >= settings.screen_height:
            enemies.remove(eplanes)



def control_ship(settings , screen , ship , bullets , ebullets , enemies):
    #获取当前按下键盘
    keys = pygame.key.get_pressed()
    #飞机移动与越界阻止（支持斜向移动）
    if keys[pygame.K_w] and ship.rect.top > 0:
        ship.rect.centery -= ship.speed
    if keys[pygame.K_s] and ship.rect.bottom < 1080:
        ship.rect.centery += ship.speed
    if keys[pygame.K_a] and ship.rect.left > 0:
        ship.rect.centerx -= ship.speed
    if keys[pygame.K_d] and ship.rect.right < 1920:
        ship.rect.centerx += ship.speed
    if keys[pygame.K_q]:
        trigger_bomb(settings , screen , enemies , ebullets)
    #获取当前系统时间
    current_time = pygame.time.get_ticks()
    if keys[pygame.K_SPACE] and settings.bullet_allowed > 0:
        #检查当前时间与上次发射时间之间的差值
        if current_time - settings.last_bullet_time > settings.bullet_delay:
            settings.bullet_sound.play()
            new_bullet = Bullet(settings , screen , ship)
            bullets.add(new_bullet)
            settings.bullet_allowed -= 1
            #更新最后一次发射的时间
            settings.last_bullet_time = current_time

def tick_control(settings):
    #限制帧率并计算本帧耗时
    settings.clock.tick(settings.tick)

def spawn_enemy(settings , screen , enemies):
    #随机生成敌机
    if random.randint(1, 100) <= 2:
        new_enemy = enemy(settings , screen)
        #随机x坐标
        limit_x = settings.screen_width - new_enemy.rect.width
        new_enemy.rect.x = random.randint(0 , limit_x)
        #初始y坐标在屏幕外一点
        new_enemy.rect.bottom = 0
        #将新敌机加入编组
        enemies.add(new_enemy)


def check_IsDestory(settings , enemies , ship , e_bullets):
    #检测是否主角与敌机或敌机子弹相撞
    collections_destory = pygame.sprite.spritecollideany(ship ,enemies) or pygame.sprite.spritecollideany(ship , e_bullets)
    if collections_destory:
        settings.main_explosion_sound.play()
        settings.game_over_sound.play()
        settings.IsDefeat = True

def check_IsBulleted(settings , bullets , enemies):
    #检测是否有子弹击中了敌机
    collisions_normal = pygame.sprite.groupcollide(bullets, enemies, True, True)
    if collisions_normal:
        #每击落一架敌机，增加分数
        settings.explosion_sound.play()
        for e in collisions_normal.values():
            settings.score += 10 * len(e)
            #击落敌机计数器加一
            settings.ready_bombs += 1 * len(e)
            settings.bullet_allowed += 1

def enemy_shoot(settings , screen , enemies , ebullets):
    #遍历敌机群，并按概率射击
    for e in enemies:
        if random.randint(1 , 1000) <= settings.ebullet_probability:
            settings.ebullet_speed = e.enemy_speed + random.randint(1 , 5)
            new_ebullet = eBullet(settings , screen , e)
            ebullets.add(new_ebullet)

def reset_game(settings , ship , bullets , e_bullets , enemies):
    #重置设置
    settings.score = 0
    settings.bullet_allowed = 10
    settings.IsDefeat = False
    #清空编组
    bullets.empty()
    e_bullets.empty()
    enemies.empty()
    #重置飞船
    ship.rect.centerx = ship.screen_rect.centerx
    ship.rect.bottom = ship.screen_rect.bottom
    #重新播放bgm
    pygame.mixer.music.play(-1)

def screen_drop(settings , screen):
    #取模保证bg_offset在0-1000循环
    settings.bg_offset = (settings.bg_offset + settings.bg_drop_speed) % settings.screen_height
    #绘制两张背景图实现无缝连接
    #第一张图根据位移向下挪
    screen.blit(background , (0 , settings.bg_offset))
    #第二张图接在第一张图的头顶上面
    screen.blit(background , (0 , settings.bg_offset - settings.screen_height))

def trigger_bomb(settings , screen , enemies_group , e_bullets):
    #触发全屏大招
    current_time = pygame.time.get_ticks()
    if settings.bombs_allowed > 0 and (current_time - settings.last_bomb_time > settings.bomb_delay):
        #计算即将被杀死的敌机并加分
        settings.score += len(enemies_group) * 10
        #清空屏幕上的所有敌对目标
        enemies_group.empty()
        e_bullets.empty()
        #消耗一个大招
        settings.bombs_allowed -= 1
        #记录最后放大招的时间点
        settings.last_bomb_time = current_time
        #视觉效果
        flash_rect = pygame.Rect(0 , 0 , settings.screen_width , settings.screen_height)
        pygame.draw.rect(screen , (255 , 255 ,255), flash_rect)
        pygame.display.flip()
        #添加音效
        settings.bomb_sound.play()

def add_bomb(settings):
    if settings.ready_bombs == 10:
        settings.bombs_allowed += 1
        settings.ready_bombs = 0