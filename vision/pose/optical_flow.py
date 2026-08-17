import cv2, numpy as np
class OpticalFlowLocalizer:
    def __init__(self,c): self.prev=None; self.pts=None
    def update(self,frame):
        g=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        if self.prev is None or self.pts is None or len(self.pts)<8:
            self.prev=g; self.pts=cv2.goodFeaturesToTrack(g,180,.01,8); return {'dx':0.,'dy':0.,'confidence':0.}
        n,s,_=cv2.calcOpticalFlowPyrLK(self.prev,g,self.pts,None,winSize=(21,21),maxLevel=3)
        if n is None: self.prev=g; self.pts=None; return {'dx':0.,'dy':0.,'confidence':0.}
        a=self.pts[s.reshape(-1)==1]; b=n[s.reshape(-1)==1]
        if len(a)<6: self.prev=g; self.pts=None; return {'dx':0.,'dy':0.,'confidence':0.}
        d=b-a; dx=-float(np.median(d[:,0])); dy=-float(np.median(d[:,1])); self.prev=g; self.pts=b.reshape(-1,1,2); return {'dx':dx,'dy':dy,'confidence':min(1.,len(a)/80)}
