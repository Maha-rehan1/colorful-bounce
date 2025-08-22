import random
import pygame 
pygame.init()
blue = pygame.Color('blue')
red = pygame.Color('red')
pink = pygame.Color('pink')
green = pygame.Color('green')
black = pygame.Color('black')
purple = pygame.Color('purple')
orange = pygame.Color('orange')

spColorchange = pygame.USEREVENT+1 
bgcolorchange = pygame.USEREVENT+2 
class sprite(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill (color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]),random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        boundaryhit = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundaryhit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundaryhit = True
        if boundaryhit == True:
            pygame.event.post(pygame.event.Event(spColorchange))
            pygame.event.post(pygame.event.Event(bgcolorchange))
    def changecolor(self):
        self.image.fill(random.choice([blue,pink,purple,orange]))
def changebg():
    global bgcolor 
    bgcolor = random.choice([red,green,black])
spgroup = pygame.sprite.Group()
sp1 = sprite(red,20,30)
sp1.rect.x = random.randint(0,480)
sp1.rect.y = random.randint(0,370)

spgroup.add(sp1)
screen = pygame.display.set_mode((500,400))
bgcolor = black
screen.fill(bgcolor)
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        elif event.type == bgcolorchange:
            changebg()
        elif event.type == spColorchange:
            sp1.changecolor()

    spgroup.update()
    screen.fill(bgcolor)
    spgroup.draw(screen)
    pygame.display.flip()
    clock.tick(240)

