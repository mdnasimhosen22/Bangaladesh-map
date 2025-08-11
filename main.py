from itertools import groupby
import pygame
pygame.init()

#image width and height

width = 640
height = 800

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Bangladesh")



img_path = "map.png"
image = pygame.image.load(img_path)
imgRect = image.get_rect()

#cell size 
w , h = 10 , 20
offsetX  = w // 2
offsetY = h // 2

def drawRect (surf,loc):
    pygame.draw.rect(surf,(0,0,0),(*loc,w,h),1)
def drawCricle(surf,loc):
    pygame.draw.circle(surf,(0, 255, 0),loc,2,2)


running = True
clock = pygame.time.Clock()
data = []

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((200,100,200))
    screen.blit(image,imgRect)

    for j in range(height // h):
        for i in range(width // w):
            x, y = (i * w , j * h)
            drawRect(screen, (x, y))

            if image.get_at((x + offsetX , y + offsetY)) != (0,0,0,0):
                drawCricle(screen,(x + offsetX , y + offsetY))
                print('#' , end= '') 
                data.append(1)


            else:
                print(' ' , end= '')
                data.append(0)
        print()
        running = False
        
    pygame.display.flip()
pygame.quit()


group = [len(list(g)) for k,g in groupby(data)]
print(group)

encodeSTR = ''.join([chr(126-val) for val in group])

print(repr(encodeSTR))