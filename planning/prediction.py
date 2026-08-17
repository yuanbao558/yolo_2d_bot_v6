from collections import deque
import math
class MotionPredictor:
    def __init__(self,c):self.c=c;self.hist={}
    def update(self,ds,frame):
        out=[]
        for d in ds:
            k=(d['label'],d.get('id','a')); h=self.hist.setdefault(k,deque(maxlen=6)); h.append((frame,d['center'])); vx=vy=0
            if len(h)>1:
                f0,p0=h[-2]; f1,p1=h[-1]; dt=max(1,f1-f0); vx=(p1[0]-p0[0])/dt; vy=(p1[1]-p0[1])/dt
            sp=math.hypot(vx,vy)
            if sp>self.c.max_prediction_speed_px: s=self.c.max_prediction_speed_px/sp; vx*=s; vy*=s
            out.append((d,vx,vy)); self.hist[k]=h
        return out
    def predict(self,d,vx,vy):
        x,y=d['center']; pts=[]; damp=self.c.prediction_damping
        for _ in range(self.c.prediction_horizon_steps): x+=vx*self.c.prediction_dt; y+=vy*self.c.prediction_dt; pts.append((x,y)); vx*=damp; vy*=damp
        return pts
