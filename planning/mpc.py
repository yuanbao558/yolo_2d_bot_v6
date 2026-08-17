from dataclasses import dataclass
import math
@dataclass
class MPCResult: action:int; sequence:tuple; cost:float; predicted_path:list
class DiscreteMPC:
    def __init__(self,c):self.c=c;self.last=0
    def sim(self,start,seq):
        x,y=start;vx=0;pts=[];dt=self.c.prediction_dt
        for a in seq:
            desired=a*self.c.mpc_speed_px; dv=max(-self.c.mpc_max_accel_px*dt,min(self.c.mpc_max_accel_px*dt,desired-vx));vx+=dv;x+=vx*dt;pts.append((x,y))
        return pts
    def solve(self,player,ref,obs,collision):
        if player is None:return MPCResult(0,(),0.,[])
        pats=[(-1,), (0,), (1,), (-1,-1),(-1,0),(0,1),(1,1),(1,0),(-1,1),(1,-1),(0,0)]
        best=None
        for p in pats:
            seq=tuple((p*(self.c.mpc_horizon//len(p)+1))[:self.c.mpc_horizon]); pred=self.sim(player['center'],seq)
            goal=min((math.dist(pred[-1],r) for r in ref),default=0); path=sum(min((math.dist(z,r) for r in ref),default=0) for z in pred); risk=collision.risk(pred,obs); smooth=sum(abs(a-self.last) for a in seq); speed=sum(abs(a) for a in seq); cost=self.c.mpc_w_goal*goal+self.c.mpc_w_path*path+self.c.mpc_w_collision*risk*100+self.c.mpc_w_smooth*smooth*40+self.c.mpc_w_speed*speed*20
            if best is None or cost<best.cost:best=MPCResult(seq[0],seq,cost,pred)
        self.last=best.action;return best
