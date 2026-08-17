import numpy as np
class LocalOccupancyGrid:
    def __init__(self,c):
        self.c=c; self.res=c.grid_resolution_px; self.size=2*c.local_grid_radius_px//self.res+1; self.center=self.size//2; self.log_odds=np.zeros((self.size,self.size),np.float32); self.visits=np.zeros((self.size,self.size),np.uint16)
    def world_to_cell(self,p,agent): return self.center+int(round((p[0]-agent[0])/self.res)),self.center+int(round((p[1]-agent[1])/self.res))
    def _u(self,x,y,d):
        if 0<=x<self.size and 0<=y<self.size:self.log_odds[y,x]=np.clip(self.log_odds[y,x]+d,-self.c.occupancy_clamp,self.c.occupancy_clamp); self.visits[y,x]+=1
    def update(self,agent,obstacles,shape):
        self.log_odds*=self.c.map_decay
        for o in obstacles:
            self._u(*self.world_to_cell(o.center,agent),self.c.occupancy_hit)
    def probability(self): return 1/(1+np.exp(-self.log_odds))
