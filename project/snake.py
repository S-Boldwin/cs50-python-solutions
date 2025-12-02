import pygame
import sys
import random



pygame.init()

class Snake(object):
    def __init__(self):
        self.length = 1
        self.positions = [((WIDTH/2) ,(HEIGHT/2))]
        self.direction = random.choice([UP,DOWN,LEFT,RIGHT])
        self.color = blue

    def get_head_position(self):
        return self.positions[0]

    def turn(self,point):
        if self.length >1 and (point[0]* -1 ,point[1]* -1) == self.direction:
            return
        else:
            self.direction = point
    def move(self):
        current = self.get_head_position()
        x,y = self.direction
        new = (((current[0]+(x*GRID_SIZE))%WIDTH),(current[1] + (y * GRID_SIZE))%HEIGHT)
        if len(self.positions) > 2 and new in self.positions[2:]:
            self.reset()
        else:
            self.positions.insert(0,new)
            if len(self.positions)>self.length:
                self.positions.pop()

    def reset(self):
        self.length = 1
        self.positions = [((WIDTH/2) ,(HEIGHT/2))]
        self.direction = random.choice([UP,DOWN,LEFT,RIGHT])
        global score
        score =0
    def draw(self,surface):
        for pos in self.positions:
            rect = pygame.Rect((pos[0],pos[1]),(GRID_SIZE,GRID_SIZE))
            pygame.draw.rect(surface,self.color,rect)
            pygame.draw.rect(surface,black,rect,1)

    def handle_keys(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.turn(UP)
                elif event.key == pygame.K_DOWN:
                    self.turn(DOWN)
                elif event.key == pygame.K_LEFT:
                    self.turn(LEFT)
                elif event.key == pygame.K_RIGHT:
                    self.turn(RIGHT)





class Food(object):
    def __init__(self):
        self.position = (0,0)
        self.color = red
        self.randomize_position()

    def randomize_position(self):
        self.position = (random.randint(0,GRID_WIDTH-1) * GRID_SIZE,random.randint(0,GRID_HEIGHT-1) * GRID_SIZE)

    def draw(self,surface):
        rect = pygame.Rect((self.position[0],self.position[1]),(GRID_SIZE,GRID_SIZE))
        pygame.draw.rect(surface,self.color,rect)
        pygame.draw.rect(surface,black,rect,1)

def drawgrid(surface):
    for y in range(0,int(GRID_HEIGHT)):
        for x in range(0,int(GRID_WIDTH)):
            if ((x + y) % 2) == 0:
                rect = pygame.Rect((x * GRID_SIZE , y * GRID_SIZE),(GRID_SIZE,GRID_SIZE))
                pygame.draw.rect(surface,grey1,rect)
            else:
                rect = pygame.Rect((x * GRID_SIZE , y * GRID_SIZE),(GRID_SIZE,GRID_SIZE))
                pygame.draw.rect(surface,grey2,rect)

def select_level(screen):
    select = True
    level =1
    speed =7

    while select:
        screen.fill(black)
        text1 = font1.render("Choose Level:",True,gold)
        text2 = font1.render("1  2  3  4",True,gold)
        screen.blit(text1, (120, 100))
        screen.blit(text2, (190, 160))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    speed =7
                    select = False
                elif event.key == pygame.K_2:
                    speed =10
                    select = False
                elif event.key == pygame.K_3:
                    speed =15
                    select = False
                elif event.key == pygame.K_4:
                    speed =18
                    select = False
    return speed


# Game variables
WIDTH = 480
HEIGHT = 480
GRID_SIZE = 20
GRID_WIDTH = WIDTH//GRID_SIZE
GRID_HEIGHT = HEIGHT//GRID_SIZE
grey1 = (93,93,93)
grey2 = (51,51,51)
blue = (8,96,168)
black = (0,0,0)
red = (255,0,0)
gold = (255,215,0)
UP = (0,-1)
DOWN = (0,1)
LEFT = (-1,0)
RIGHT = (1,0)
font = pygame.font.Font("freesansbold.ttf",30)
font1 = pygame.font.Font("PlayfairDisplay.ttf",36)


def main():
    pygame.init()

    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WIDTH,HEIGHT),0,32)
    speed = select_level(screen)

    surface = pygame.Surface(screen.get_size())
    surface = surface.convert()

    drawgrid(surface)

    snake = Snake()
    food = Food()
    global score
    score = 0
    while True:
        clock.tick(speed)
        snake.handle_keys()
        drawgrid(surface)
        snake.move()
        if snake.get_head_position() == food.position:
            score +=1
            snake.length +=1
            food.randomize_position()
        snake.draw(surface)
        food.draw(surface)
        screen.blit(surface,(0,0))
        text = font.render("Score {0}".format(score),True,gold)
        screen.blit(text,(5,10))

        pygame.display.update()


if __name__ == "__main__":
    main()
