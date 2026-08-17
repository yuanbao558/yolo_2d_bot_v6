class SimDetector:
    def detect(self,frame,w):
        out=[];sx=w.x-w.camera_x;sy=w.y;out.append({'id':1,'label':'player','bbox':(int(sx-30),int(sy-30),60,60),'center':(int(sx),int(sy)),'confidence':.98});px,py=w.portal[w.map_name];px-=w.camera_x;out.append({'id':10,'label':'portal','bbox':(int(px-40),py-40,80,80),'center':(int(px),py),'confidence':.95})
        for i,(x,y,v) in enumerate(w.targets):sx=x-w.camera_x;out.append({'id':50+i,'label':'target','bbox':(int(sx-20),int(y-20),40,40),'center':(int(sx),int(y)),'confidence':.92})
        for i,(x,y,ww,hh,v) in enumerate(w.obstacles):sx=x-w.camera_x;out.append({'id':200+i,'label':'obstacle','bbox':(int(sx),int(y),int(ww),int(hh)),'center':(int(sx+ww/2),int(y+hh/2)),'confidence':.89})
        return out
