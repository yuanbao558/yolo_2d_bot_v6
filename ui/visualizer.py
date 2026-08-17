from datetime import datetime
from pathlib import Path
import cv2
class Visualizer:
    def __init__(self,c):self.c=c;self.show_panel=True;self.show_path=True;self.show_local_grid=True;self.show_global_map=True;self.show_predictions=True;self.show_collision=True;from ui.debug_panel import DebugPanel;self.panel=DebugPanel(c.debug_panel_width);Path('outputs').mkdir(exist_ok=True)
    def save_frame(self,img):
        p=datetime.now().strftime('outputs/v6_%Y%m%d_%H%M%S.jpg');cv2.imwrite(p,img);print('[saved]',p)
    def render(self,f,r,fps):
        img=f.copy();cam=r['camera']
        if self.show_path:
            pts=[(int(x-cam.x),int(y-cam.y)) for x,y in r['reference_screen']]
            for a,b in zip(pts[:-1],pts[1:]):cv2.arrowedLine(img,a,b,(255,255,255),2,tipLength=.14)
        if self.show_predictions:
            for kind,pts in r['predictions']:
                prev=None
                for p in pts:
                    q=(int(p[0]),int(p[1]));
                    if prev:cv2.line(img,prev,q,(255,180,0) if kind in ('portal','target') else (0,180,255),2)
                    prev=q
        for t in r['tracks']:
            x,y,w,h=t['bbox'];q=t.get('fused_confidence',t['confidence']);cv2.rectangle(img,(x,y),(x+w,y+h),(255,255,255),2);cv2.putText(img,f"{t['label']}#{t.get('id')} F={q:.2f}",(x,max(18,y-6)),cv2.FONT_HERSHEY_SIMPLEX,.42,(255,255,255),2)
        if self.show_panel:img=self.panel.render(img,r,fps)
        cv2.putText(img,'ESC quit | SPACE pause | D debug | G path | O grid | M global | P prediction | C collision | F relocalize | S screenshot | L log | R record',(15,img.shape[0]-14),cv2.FONT_HERSHEY_SIMPLEX,.36,(225,225,225),1);return img
