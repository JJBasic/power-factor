import pyxel
from dataclasses import dataclass
from typing import *

@dataclass(frozen=True)
class sprite_object:
    x : int
    y : int
    img : int
    u : int
    v : int
    w : int
    h : int

stack : TypeAlias = List[sprite_object]

#pallet should be loaded to draw screen!!!
def draw_background(screen_queue: stack) -> None:
    for frame in screen_queue:
        pyxel.blt(
            frame.x, frame.y,
            frame.img, frame.u, frame.v,
            frame.w, frame.h
        )


#draws a sprite using indexes at indexed spot on screen
def grid_draw(sp_x : int, sp_y : int, sp_name : str, dr_x : int, dr_y : int, tile_size : int) -> None:
    pyxel.load(sp_name)
    pyxel.bltm(dr_x * tile_size, dr_y * tile_size, 0, sp_x * tile_size, sp_y * tile_size,tile_size,tile_size)


