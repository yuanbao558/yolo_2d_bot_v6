from dataclasses import dataclass
@dataclass
class CameraPose:
    x:float=0.; y:float=0.; confidence:float=0.; orb_conf:float=0.; flow_conf:float=0.
class CameraPoseFusion:
    def __init__(self,c,orb,flow): self.c=c; self.orb=orb; self.flow=flow; self.pose=CameraPose()
    def update(self,frame,force=False):
        if force:self.pose=CameraPose()
        a=self.orb.update(frame); b=self.flow.update(frame); cs=[z for z in(a,b) if z['confidence']>0]
        if cs:
            t=sum(z['confidence'] for z in cs); dx=sum(z['dx']*z['confidence'] for z in cs)/t; dy=sum(z['dy']*z['confidence'] for z in cs)/t; q=self.c.camera_smoothing; self.pose.x+=q*dx; self.pose.y+=q*dy; self.pose.confidence=min(1,sum(z['confidence'] for z in cs)/len(cs))
        else:self.pose.confidence*=.9
        self.pose.orb_conf=a['confidence']; self.pose.flow_conf=b['confidence']; return self.pose
