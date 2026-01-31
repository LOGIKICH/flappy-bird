from pygame import *
from BirdClass import Bird
from PipeClass import Pipe
from random import randint
init()

window_size = 1200,600
FPS = 60
running = True

screen = display.set_mode(window_size)
display.set_caption("Flappy bird")
clk = time.Clock()

player = Bird(100,200,100,100,(0,255,0))

def generate_pipes(count, width = 140, gap = 280, min_height = 50,
                   max_height = 480, distance = 650):
    
    pipes = []
    start_x = window_size[0]
    for i in range(count):
        height = randint(min_height,max_height)
        top_pipe = Pipe(start_x,0,width,height,(255,255,0))
        bottom_pipe = Pipe(start_x, height+gap,width, window_size[1] - (height + gap))
        pipes.extend([top_pipe,bottom_pipe])
        start_x += distance
    return pipes
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

    screen.fill((0, 0, 0))
    
    player.draw(screen)
    player.move()
    
    display.update()
    clk.tick(FPS)