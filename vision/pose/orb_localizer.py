import cv2, numpy as np
class ORBLocalizer:
    def __init__(self,c): self.orb=cv2.ORB_create(nfeatures=800); self.kp=None; self.des=None
    def update(self,frame):
        g=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY); kp,des=self.orb.detectAndCompute(g,None)
        if self.des is None or des is None: self.kp,self.des=kp,des; return {'dx':0.,'dy':0.,'confidence':0.}
        ms=cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(self.des,des,k=2); good=[a for a,b in ms if a.distance<.72*b.distance]
        dx=dy=0.
        if len(good)>=6:
            dx=-float(np.median([kp[m.trainIdx].pt[0]-self.kp[m.queryIdx].pt[0] for m in good])); dy=-float(np.median([kp[m.trainIdx].pt[1]-self.kp[m.queryIdx].pt[1] for m in good]))
        self.kp,self.des=kp,des; return {'dx':dx,'dy':dy,'confidence':min(1.,len(good)/32)}
