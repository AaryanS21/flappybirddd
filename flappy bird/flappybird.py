import pygame
import random
pygame.init()

#constants
fps = 60
W,H = 700,600
White = (255,255,255)
screen = pygame.display.set_mode((W,H))

pygame.display.set_caption('Flappy Bird')
font = pygame.font.SysFont('Bauhaus 93',60)
#bg = pygame.image.load('flappy bird/images/background.png')
#ground_image = pygame.image.load('flappy bird/images/grass.png')
#restart_image = pygame.image.load('flappy bird/images/restart.png')

bg = pygame.image.load('images/background.png')
ground_image = pygame.image.load('images/grass.png')
restart_image = pygame.image.load('images/restart.png')
ground_scroll = 0
scroll_speed = 5
flying = False
game_over = False
pipe_gap = 150
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks() - pipe_frequency
score = 0
passed_pipe = False

def draw_text(text,font,color,x,y):
    screen.blit(font.render(text,True,color),(x,y))

def reset_game():
    pipe_group.empty()
    flappy.rect.center = (100,H//2)
    global score,passed_pipe

class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.images = [pygame.image.load(f'images/bird{i}.png') for i in range(1,4)]
        self.index = 0
        self.counter = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect(center=(x,y))
        self.vel = 0
        self.clicked = False
    
    def update(self):
        if flying:
            self.vel = min(self.vel + 0.5,8)
            self.rect.y += int(self.vel)
        if not game_over:
            if pygame.mouse.get_pressed()[0]and not self.clicked:
                self.clicked = True
                self.vel = -10
            if not pygame.mouse.get_pressed()[0]:
                self.clicked = False
            self.counter += 1 
            if self.counter >5:
                self.counter = 0
                self.index = (self.index + 1)% len(self.images)
            self.image = pygame.transform.rotate(self.images[self.index],self.vel*-2)
        else:
            self.image = pygame.transform.rotate(self.images[self.index],-90)
            
#-----Sprite Groups----
bird_group = pygame.sprite.Group()
pipe_group = pygame.sprite.Group()

# create instances(objects)
flappy = Bird(100,H//2)
bird_group.add(flappy)
#restart_button = Button(W//2-50, H//2-100, restart_image)
clock = pygame.time.Clock()
running = True
while running:
    clock.tick(fps)
    screen.blit(bg,(0,0))
    if not game_over and flying:
        time_now = pygame.time.get_ticks()












        bird_group.update()
        bird_group.draw(screen)
        #pipe_group.draw(screen)
        draw_text(str(score),font,White,W//2,20)







        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and not flying and not game_over:
                flying = True
        pygame.display.update()
pygame.quit()







        

