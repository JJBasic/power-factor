import pyxel
import procedural
from screen_handler import *
from dataclasses import dataclass

WINDOW_WIDTH:  int = 320
WINDOW_HEIGHT: int = 160
TILE_SIZE    : int = 16

background_stack : stack = []

class App:
    def __init__(self):
        #init. and arguments for game instance
        pyxel.init(WINDOW_WIDTH, WINDOW_HEIGHT,title="POWER FACTOR",fps=60)
        self.x = 0
        pyxel.mouse(True)

        #initalize screen handeler and create background 
        pyxel.load("assets/background.pyxres")
        background_stack.extend(procedural.background(WINDOW_WIDTH,WINDOW_HEIGHT,TILE_SIZE,TILE_SIZE,3,3,0))
        pyxel.playm(0,loop=False)

        

        #instantiate!
        pyxel.run(self.update, self.draw)
        
    def update(self):
        pass

    
    def draw(self):
        draw_background(background_stack)
        pyxel.text(6.5*16,8*16,"PRESS ENTER KEY TO START",0)


App()