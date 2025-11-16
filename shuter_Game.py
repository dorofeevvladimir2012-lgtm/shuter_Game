# ! Создай собственный Шутер!
from random import randint
from pygame import *
from time import time as timer
win_width = 700
win_heigh = 500
window = display.set_mode((win_width, win_heigh))
display.set_caption('shooter game')
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_heigh))

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
mixer.music.set_volume(0.2)
game = True
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 615:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > 500:
            lost += 1
            self.rect.x = randint(50, 600)
            self.rect.y = 0
bullets = sprite.Group()
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
monsters = sprite.Group()
for i in range(5):
    monster = Enemy('ufo.png', randint(50, 600), -50, 80, 50, randint(1, 5))
    monsters.add(monster)
ship = Player('rocket.png', 5, 400, 80, 100, 10)
lost = 0
font.init()
font1 = font.SysFont('Arial', 36)
font2 = font.SysFont('Arial', 80)
win = font2.render('YOU WIN!', True, (255, 255, 255))
lose = font2.render('YOU LOSE!', True, (255, 255, 255))
score  = 0
finish = False
font3 = font.SysFont('Arial', 40)
asteroids = sprite.Group()
for i in range(2):
    asteroid = Enemy('asteroid.png', randint(30, 650), -40, 80, 50, randint(1, 5))
    asteroids.add(asteroid)
life  = 3
rel_time = False
num_fire = 0
while game:

    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    num_fire += 1
                    ship.fire()
                if num_fire >= 5 and rel_time == False:
                    rel_time = True
                    last_time = timer()
    if not finish:
        window.blit(background, (0, 0))
        ship.reset()
        ship.update()
        bullets.update()
        monsters.draw(window)
        bullets.draw(window)
        monsters.update()
        asteroids.draw(window)
        asteroids.update()
        if sprite.spritecollide(ship, monsters, False) or sprite.spritecollide(ship, asteroids, False):
            sprite.spritecollide(ship, monsters, True)
            sprite.spritecollide(ship, asteroids, True)
            life -= 1
        if rel_time == True:
            new_time = timer()
            if new_time - last_time < 3:
                reload_text = font1.render('wait reload.....', True, (150, 0, 0))
                window.blit(reload_text, (260, 460))
            else:
                num_fire = 0
                rel_time = False
        if life == 3:
            text_life = font3.render(str(life), True, (0, 150, 0))
            window.blit(text_life, (640, 15))
        if life == 2:
            text_life = font3.render(str(life), True, (150, 150, 0))
            window.blit(text_life, (640, 15))
        if life == 1:
            text_life = font3.render(str(life), True, (150, 0, 0))
            window.blit(text_life, (640, 15))
        skip = font1.render('пропущено: '+ str(lost), True, (255,255,255) )
        window.blit(skip, (10, 50))
        text = font1.render('Счет:' + str(score), True, (255, 255, 255))
        window.blit(text, (10, 20))
        if lost >= 10:
            window.blit(lose, (200, 200))
            finish = True
        if life == 0:
            window.blit(lose, (200, 200))
            finish = True
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for i in collides:
            score += 1
            monster = Enemy('ufo.png', randint(0, 620), -40, 80, 50, randint(1, 5))
            monsters.add(monster)
        if score >= 10:
            window.blit(win, (200, 200))
            finish = True 
    display.update()
    time.delay(50)
