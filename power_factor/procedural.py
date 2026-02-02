import pyxel
from screen_handler import *


#generates a random background from a tilemap, randomizes
def background(screen_w : int, screen_h : int, tile_w : int, tile_h : int,tilemap_domain : int, tilemap_range : int, img_bank : int) -> stack:
    return_stack : stack = []
    for r in range(screen_h // tile_h):
        for c in range(screen_w // tile_w):
            return_stack.append(sprite_object(
                x = c * tile_w,
                y = r * tile_h,
                img = img_bank,
                u = pyxel.rndi(0, tilemap_domain - 1) * tile_w,
                v = pyxel.rndi(0, tilemap_range - 1) * tile_h,
                w = tile_w,
                h = tile_h
            ))
    return return_stack