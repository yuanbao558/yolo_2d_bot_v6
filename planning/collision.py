import math
class CollisionForecaster:
    def __init__(self,c):self.c=c
    def risk(self,agent,obs):
        if not agent or not obs:return 0.
        s=0;n=0;r=self.c.mpc_collision_radius_px
        for i,a in enumerate(agent):
            for p in obs:
                if i>=len(p):continue
                d=math.hypot(a[0]-p[i][0],a[1]-p[i][1]); s+=max(0,(2*r-d)/r); n+=1
        return s/max(1,n)
    def time_to_collision(self,agent,obs):
        r=self.c.mpc_collision_radius_px
        for i,a in enumerate(agent):
            for p in obs:
                if i<len(p) and math.hypot(a[0]-p[i][0],a[1]-p[i][1])<=r:return i*self.c.prediction_dt
        return None
