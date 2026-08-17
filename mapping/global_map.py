import numpy as np
class GlobalOccupancyMap:
    def __init__(self,c): self.c=c; self.res=c.grid_resolution_px; self.size=2*c.global_grid_radius_cells+1; self.center=self.size//2; self.log_odds=np.zeros((self.size,self.size),np.float32); self.version=0
    def world_to_cell(self,p): return self.center+int(round(p[0]/self.res)),self.center+int(round(p[1]/self.res))
    def cell_to_world(self,p): return (p[0]-self.center)*self.res,(p[1]-self.center)*self.res
    def fuse(self,p,d):
        x,y=self.world_to_cell(p)
        if 0<=x<self.size and 0<=y<self.size:self.log_odds[y,x]=np.clip(self.log_odds[y,x]+d,-self.c.occupancy_clamp,self.c.occupancy_clamp)
    def stitch_local(self,local,agent):
        c=local.center
        for y in range(0,local.size,6):
            for x in range(0,local.size,6):
                v=float(local.log_odds[y,x])
                if abs(v)<.03:continue
                self.fuse((agent[0]+(x-c)*local.res,agent[1]+(y-c)*local.res),v*.05)
        self.version+=1
    def is_blocked(self,p,r=1):
        x,y=self.world_to_cell(p)
        for oy in range(-r,r+1):
            for ox in range(-r,r+1):
                a,b=x+ox,y+oy
                if 0<=a<self.size and 0<=b<self.size and self.log_odds[b,a]>=self.c.occupancy_threshold:return True
        return False
