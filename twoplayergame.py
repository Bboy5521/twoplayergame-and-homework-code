import pygame, random,pyautogui, time
pygame.init()

WIDTH,HEIGHT=pyautogui.size()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("fly the rocket")

Bg1=pygame.image.load("space.jpg")
Bg1=pygame.transform.scale(Bg1,(WIDTH,HEIGHT))

rocket=pygame.image.load("rocket.png")
astronaut=pygame.image.load("astro.png")
rocket=pygame.transform.scale(rocket,(200,200))
astronaut=pygame.transform.scale(astronaut,(200,200))
print(rocket)

rx,ry=300,HEIGHT/2
ax,ay=WIDTH-500,HEIGHT/2
def display(displayleft,right,leftbullets,rightbullets,rocketscore,astronautscore):
    screen.blit(Bg1,(0,0))
    screen.blit(rocket,(rx,ry))
    screen.blit(astronaut,(ax,ay))   
def main():
    global rx,ry,ax,ay
    left=pygame.Rect(300,HEIGHT/2,200,200)
    right=pygame.Rect(WIDTH-500,HEIGHT/2,200,200)
    leftbullets=[]
    rightbullets=[]
    rocketscore=0
    astronautscore=0
    while True:
        display(left,right,leftbullets,rightbullets,rocketscore,astronautscore)
        for i in pygame.event.get():
            print(i)
            if i.type==pygame.QUIT:
                pygame.quit()
            if i.type==pygame.KEYDOWN:
                if i.key==pygame.K_UP:
                    left.y-=10
                if i.key==pygame.K_DOWN:
                    left.y+=10
                if i.key==pygame.K_LEFT:
                    left.x-=10
                if i.key==pygame.K_RIGHT:
                    left.x-=10
                if i.key==pygame.K_w:
                  right.y-=10
                if i.key==pygame.K_s:
                    right.y+=10
                if i.key==pygame.K_a:
                    right.x-=10
                if i.key==pygame.K_d:
                    right.x-=10
        pygame.display.update()
main()  