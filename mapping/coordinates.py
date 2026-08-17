from dataclasses import dataclass
@dataclass
class WorldPoint: x:float; y:float
class CoordinateSystem:
    def __init__(self,c): self.c=c; self.cam_x=0.; self.cam_y=0.
    def update_camera(self,p): self.cam_x=p.x; self.cam_y=p.y
    def screen_to_world_px(self,p): return p[0]+self.cam_x,p[1]+self.cam_y
    def world_to_screen_px(self,p): return int(p[0]-self.cam_x),int(p[1]-self.cam_y)
    def screen_to_world(self,p): x,y=self.screen_to_world_px(p); return WorldPoint(x,y)
