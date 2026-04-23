import pygame
from random import randint
import json, os

# snake head class
class Snake(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        snake_head = pygame.image.load("snake head.png").convert_alpha()
        self.snake_head = pygame.transform.scale(snake_head, (100,100))
        self.snake_head_right = pygame.transform.rotate(self.snake_head, 180)
        self.snake_head_up = pygame.transform.rotate(self.snake_head, -90)
        self.snake_head_down = pygame.transform.rotate(self.snake_head, 90)

        snake_body = pygame.image.load("snake body.png").convert_alpha()
        self.snake_body = pygame.transform.scale(snake_body, (100,100))

        snake_tail = pygame.image.load("snake tail.png").convert_alpha()
        self.snake_tail = pygame.transform.scale(snake_tail, (100, 100))

        self.image = self.snake_head
        self.rect = self.image.get_rect(center= (500, 300))

        self.sb_image = self.snake_body 
        self.sb_up = pygame.transform.rotate(self.snake_body, -90)
        self.sb_down = pygame.transform.rotate(self.snake_body, 90)
        self.sb_right = pygame.transform.rotate(self.snake_body, 180)
        self.sb_rect = self.snake_body.get_rect(center= (550, 300))
        

        self.st_image = self.snake_tail
        self.st_up = pygame.transform.rotate(self.snake_tail, -90)
        self.st_down = pygame.transform.rotate(self.snake_tail, 90)
        self.st_right = pygame.transform.rotate(self.snake_tail, 180)
        self.st_rect = self.snake_tail.get_rect(center= (650, 300))

        
        self.positions = [(self.rect.center, 'left')]
        self.delay = 10
        self.length = 1

        self.direction = "left"

    # take player input and animate snake's head   
    def player_input(self):
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and self.direction != "right":
            self.image = self.snake_head
            self.direction = "left"
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and self.direction != "left":
            self.image = self.snake_head_right
            self.direction = "right"
        if (keys[pygame.K_w] or keys[pygame.K_UP]) and self.direction != "down":
            self.image = self.snake_head_up
            self.direction = "up"
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and self.direction != "up":
            self.image = self.snake_head_down
            self.direction = "down"

    def body_collision(self):
        global game_over
        mx, my = self.rect.centerx, self.rect.centery
        tx, ty = self.st_rect.x, self.st_rect.y
        for (bx, by), _ in self.positions[self.delay:]:
            if (abs(mx-bx)<=5 and abs(my-by)<=5):
                game_over = True

    def draw_body(self, surface):
        if self.length > 1:
            for i in range(6, len(self.positions) - 4, 6):
                pos, direction = self.positions[i]
                if direction == 'left':
                    image = self.snake_body
                if direction == 'up':
                    image = self.sb_up
                if direction == 'down':
                    image = self.sb_down
                if direction == 'right':
                    image = self.sb_right
                    
                self.sb_rect = image.get_rect(center= pos)

                surface.blit(image, self.sb_rect)

    # draw and animate snake's tail
    def draw_tail(self, surface):
        if self.length > 0 and len(self.positions) > self.delay:
            pos, direction = self.positions[-1]
            st_rect = pos

            if direction == 'left':
                image = self.snake_tail
            if direction == 'right':
                image = self.st_right
            if direction == 'up':
                image = self.st_up
            if direction == 'down':
                image = self.st_down
            
            self.st_rect = image.get_rect(center= st_rect)

            surface.blit(image, self.st_rect)

    def apply_movement(self):
        if self.direction == "left":
            self.rect.x -= 10
        if self.direction == "right":
            self.rect.x += 10
        if self.direction == "up":
            self.rect.y -= 10
        if self.direction == "down":
            self.rect.y += 10


        self.positions.insert(0, (self.rect.center, self.direction))
        max_length = self.length * self.delay + 1
        if len(self.positions) > max_length:
            self.positions.pop()

    def update(self, surface):
        self.player_input()
        self.apply_movement()
        self.draw_tail(surface)
        self.draw_body(surface)
        self.body_collision()
        
class Fruit(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        apple = pygame.image.load("apple.png").convert_alpha()
        apple = pygame.transform.scale(apple, (80, 80))
        self.image = apple
        self.rect = pygame.Rect(randint(50,950),randint(50,550), 10, 10)



# collision with a wall
def wall_collision():
    global game_over
    head = player.sprite.rect
    if head.left <= -50 or head.right >= 1050 or head.bottom >= 650 or head.top <= -50:
        return True
    return False

# eat the fruit
def fruit_eaten():
    global points, fruit_displayed
    if pygame.sprite.spritecollide(player.sprite,fruits, True):
        fruits.empty()
        player.sprite.length += 1
        points += 1
        fruit_displayed = False
        powerup.play()

# initialization
pygame.init()
pygame.mixer.init()

powerup = pygame.mixer.Sound("powerUp.wav")
hithurt = pygame.mixer.Sound("hitHurt.wav")

screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

# variables 
points = 0
highscore = 0
running = True
game_over = False
hithurt_played = False
fruit_displayed = False

# groups 
player = pygame.sprite.GroupSingle()
player.add(Snake())

fruits = pygame.sprite.Group()

# fonts
points_font = pygame.font.Font(None, 60)
game_over_font = pygame.font.Font(None, 120)

# Background surface
grass = pygame.image.load("pixilart-drawing.png").convert()
grass = pygame.transform.scale(grass, (1000, 600))

# texts

game_over_surf = game_over_font.render("Game Over", False, "red")
game_over_rect = game_over_surf.get_rect(center = (500, 300))

 # check if there's a highscore, if so, load it as the highscore
if os.path.exists("highscore.json"):
    with open("highscore.json", "r") as file:
        data = json.load(file)
        highscore = data.get("highscore", 0)
else:
    highscore = 0
# save the highscore locally
data = {
    "highscore": highscore
}

# game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        # restart
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and game_over:
                game_over = False
                points = 0
                player.sprite.rect.center = (500, 300)
                player.sprite.positions.clear()
                player.sprite.length = 1
                hithurt_played = False

        
        if not game_over and not fruit_displayed:
            fruits.add(Fruit())
            fruit_displayed = True
    
   
    

    if not game_over:
        # show and move the snake
        screen.blit(grass, (0,0))
        player.draw(screen)
        player.update(screen)



        # highscore logic
        if points > highscore:
            highscore = points
            with open("highscore.json", "w") as file:
                        json.dump({"highscore": highscore}, file, indent=4)

        # create the points and highscore surface & rect
        pts_hs_srf = points_font.render(f"You scored {points} point/s! (Your highscore is {highscore})", False, "black")
        pts_hs_rect = pts_hs_srf.get_rect(center= (500, 400))   
       
        # spawn fruit and check if it's eaten
        fruits.draw(screen)
        fruit_eaten()

        # check if the snake has lost
        if wall_collision():
            game_over = True
            
    if game_over:
        if not hithurt_played:
                hithurt.play()
                hithurt_played = True

        screen.blit(game_over_surf,game_over_rect)
        screen.blit(pts_hs_srf, pts_hs_rect)
    pygame.display.update()
    clock.tick(20)