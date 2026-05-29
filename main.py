import pygame

pygame.init()
WIDTH = 500 
HEIGHT = 500

COLOR = (0, 255, 213)
back = COLOR

FPS = 40

speed_x = 3
speed_y = 3

class Area():
    def __init__(self, x, y, width, height, color): 
        self.rect = pygame.Rect(x, y, width, height) 
        self.fill_color = color 
    def colliderect(self, rect):
        return self.rect.colliderect(rect)
    


    def draw_rectangle(self): 
        if self.fill_color:
            pygame.draw.rect(screen, self.fill_color, self.rect) 

class Picture(Area): 
    def __init__(self, image_f, x,y, width, height, color):
        super().__init__(x, y, width, height, color)
        self.image = pygame.image.load(image_f)


    def draw(self, shift_x, shift_y): 
        self.draw_rectangle() 
        screen.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

class Label(Area): 
    def set_text(self, text, fsize=12, text_color=(0, 0, 0)):
        self.image = pygame.font.Font(None, fsize).render(text, True, text_color)
    def draw(self, shift_x, shift_y):
        self.draw_rectangle()
        screen.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))
    
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

platform_y = 430
platform = Picture('platform1.png', 200, platform_y, 100, 30, (0, 255, 213))
time = pygame.time.Clock()
ball = Picture('ball1.png',200, 350, 50, 50, (0, 255, 213))
enemy = Picture('enemy1.png', 0, 0, 30, 30, (0, 255, 213))
game_over = False
monsters = []
n = 9
start_x = 0
start_y = 0
for j in range(3):
    x = start_x + (27 * j)
    y = start_y + (54 * j)
    for i in range(n):
        monster = Picture('enemy1.png', x, y, 50, 50, (0, 255, 213))
        monsters.append(monster)
        x += 55
    n -= 1

move_right = False
move_left = False   
while not game_over:
    ball.rect.x += speed_x
    ball.rect.y += speed_y
    if ball.colliderect(platform.rect):
        speed_y *= -1
    if ball.rect.y < 0:
        speed_y *= -1
    if ball.rect.x > 450 or ball.rect.x < 0:
        speed_x *= -1
    screen.fill(COLOR)
    platform.draw(0, 0)
    ball.draw(0, 0)
    for m in monsters:
        m.draw(0, 0)
        if m.rect.colliderect(ball.rect):
            monsters.remove(m)
            speed_y *= -1
        
    if ball.rect.y > (platform_y + 20):
        time_text = Label(150, 150, 50, 50, back)
        time_text.set_text('YOU LOSE', 60, (255, 0, 0))
        time_text.draw(10, 10)
        game_over = True

    
    if len(monsters) == 0:
        time_text = Label(150, 150, 50, 50, back)
        time_text.set_text('YOU WIN', 60, (0, 200, 0))
        time_text.draw(10, 10)
        game_over = True 


    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                move_right = True
            if event.key == pygame.K_a:  
                move_left = True  
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                move_right = False
            if event.key == pygame.K_a:
                move_left = False


    if move_right:
        platform.rect.x += 8
    if move_left:
        platform.rect.x -= 8
    
    pygame.display.update()

    time.tick(FPS)

pygame.display.update()
