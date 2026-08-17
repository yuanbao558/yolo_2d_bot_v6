from ultralytics import YOLO
class YOLOTracker:
    def __init__(self,model_path,tracker_yaml,confidence,iou): self.model=YOLO(model_path); self.tracker_yaml=tracker_yaml; self.confidence=confidence; self.iou=iou
    def track(self,frame):
        rs=self.model.track(source=frame,persist=True,tracker=self.tracker_yaml,conf=self.confidence,iou=self.iou,verbose=False)
        if not rs:return []
        r=rs[0]; out=[]
        for b in r.boxes:
            cid=int(b.cls[0].item()); conf=float(b.conf[0].item()); lab=str(r.names[cid]).lower(); tid=int(b.id[0].item()) if b.id is not None else None
            x1,y1,x2,y2=map(int,b.xyxy[0].tolist()); out.append({'id':tid,'label':lab,'bbox':(x1,y1,x2-x1,y2-y1),'center':((x1+x2)//2,(y1+y2)//2),'confidence':conf})
        return out
