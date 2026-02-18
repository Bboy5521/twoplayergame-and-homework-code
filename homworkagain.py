import pygame, random, pyautogui, time
pygame.init()

WIDTH,HEIGHT = pyautogui.size()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("fly the rocket")

Bg1 = pygame.image.load("space.jpg")
Bg1 = pygame.transform.scale(Bg1,(WIDTH,HEIGHT))

rocket = pygame.image.load("rocket.png")
astronaut = pygame.image.load("astro.png")
alien = pygame.image.load("alien.png")   # new character

rocket = pygame.transform.scale(rocket,(200,200))
astronaut = pygame.transform.scale(astronaut,(200,200))
alien = pygame.transform.scale(alien,(150,150))

rx,ry = 300,HEIGHT/2
ax,ay = WIDTH-500,HEIGHT/2
alx,aly = WIDTH/2,100   

rect_x, rect_y = 100,100

def display():
    screen.blit(Bg1,(0,0))
    screen.blit(rocket,(rx,ry))
    screen.blit(astronaut,(ax,ay))
    screen.blit(alien,(alx,aly))
    
    pygame.draw.rect(screen,(255,0,0),(rect_x,rect_y,100,100))  # moving rect

def main():
    global rx,ry,ax,ay,alx,aly,rect_x,rect_y
    
    clock = pygame.time.Clock()
    
    while True:
        clock.tick(60)
        display()
        
        for i in pygame.event.get():
            
            if i.type == pygame.QUIT:
                pygame.quit()
                quit()
            
            if i.type == pygame.MOUSEBUTTONDOWN:
                ry -= 30
            
            if i.type == pygame.KEYDOWN:
        
                if i.key == pygame.K_UP:
                    rect_y -= 20
                if i.key == pygame.K_DOWN:
                    rect_y += 20
                if i.key == pygame.K_LEFT:
                    rect_x -= 20
                if i.key == pygame.K_RIGHT:
                    rect_x += 20

                if i.key == pygame.K_w:
                    ay -= 10
                if i.key == pygame.K_s:
                    ay += 10
                if i.key == pygame.K_a:
                    ax -= 10
                if i.key == pygame.K_d:
                    ax += 10
        
        pygame.display.update()

main()
