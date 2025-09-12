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

#  ---Aryan's path-------
bg = pygame.image.load('flappy bird/images/background.png')
ground_image = pygame.image.load('flappy bird/images/grass.png')
restart_image = pygame.image.load('flappy bird/images/restart.png')
'''
#-------------priya------------
bg = pygame.image.load('L11flappyBird\img/bg.png') 
ground_image = pygame.image.load('L11flappyBird\img\ground.png')  
restart_image = pygame.image.load('L11flappyBird\img\Restart.png')  
#------------------------------
'''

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
        # priya's path
        self.images = [pygame.image.load(f'L11flappyBird\img\Bird{i}.png') for i in range(1,4)]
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

class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,pos):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('L11flappyBird\img\pipe.png')
        if pos == 1:
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect = self.image.get_rect(bottomleft=(x,y - pipe_gap//2))
        else:
            self.rect = self.image.get_rect(topleft=(x,y + pipe_gap//2))
    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

class Button:
    def __init__(self,x,y,image):
        self.image = image
        self.rect = self.image.get_rect(topleft=(x,y))
    def draw(self):
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos)\
        and pygame.mouse.get_pressed()[0]:
            return True
        screen.blit(self.image,self.rect)
        return False
        
            
            
#-----Sprite Groups----
bird_group = pygame.sprite.Group()
pipe_group = pygame.sprite.Group()

# create instances(objects)
flappy = Bird(100,H//2)
bird_group.add(flappy)
restart_button = Button(W//2-50, H//2-100, restart_image)

clock = pygame.time.Clock()
running = True
while running:
    clock.tick(fps)
    screen.blit(bg,(0,0))
    if not game_over and flying:
        time_now = pygame.time.get_ticks()

        if time_now - last_pipe > pipe_frequency:
            pipe_height = random.randint(-100,100)
            Pipe(W,H//2 + pipe_height,-1).add(pipe_group)
            Pipe(W,H//2 + pipe_height,+1).add(pipe_group)
            last_pipe = time_now

        ground_scroll = (ground_scroll - scroll_speed)% 35
        pipe_group.update()
    screen.blit(ground_image,(ground_scroll,568))





    bird_group.update()
    bird_group.draw(screen)
    #CORRECTION
    pipe_group.draw(screen) # uncomment this line to show the pipes
    draw_text(str(score),font,White,W//2,20)

    if (pipe_group)\
        and (flappy.rect.left> pipe_group.sprites()[0].rect.left)\
        and (flappy.rect.right < pipe_group.sprites()[0].rect.right)\
        and (not passed_pipe):
        passed_pipe = True

    # 
    if (passed_pipe and pipe_group)\
        and (flappy.rect.left > pipe_group.sprites()[0].rect.right):
        score += 1 
        passed_pipe = False

    #collision with pipe
    if pygame.sprite.groupcollide(bird_group,pipe_group,False,False)\
    or flappy.rect.top < 0 or flappy.rect.bottom >= 568:
        game_over = True
        flying = False

    if game_over:
        if restart_button.draw():
            reset_game()
            game_over = False


    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and not flying and not game_over:
            flying = True
    pygame.display.update()
pygame.quit()







        

