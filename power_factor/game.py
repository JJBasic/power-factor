import pyxel
import procedural
from screen_handler import *


FLAG_BOOT : bool = False

@dataclass(frozen=True)
class frame_update():

    current_frame : stack
    
    def returnNextFrame() -> None:
        if FLAG_BOOT == False:
           pass
        else:
            pass

    def generate() -> None:
        pass
    