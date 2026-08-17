import cv2
class DebugPanel:
    def __init__(self,w):self.w=w
    def render(self,img,r,fps):
        x0=img.shape[1]-self.w; ov=img.copy();cv2.rectangle(ov,(x0,0),(img.shape[1],img.shape[0]),(14,17,22),-1);img[:]=cv2.addWeighted(ov,.92,img,.08,0);c=r['camera'];lines=['V6 PREDICTIVE AGENT',f"MAP       : {r['map_name']}",f"BEHAVIOR  : {r['behavior_status']}",f"ACTION    : {r['action'].value}",f"FPS       : {fps:.1f}",f"CAM XY    : {c.x:.1f},{c.y:.1f}",f"CAM CONF  : {c.confidence:.2f}",f"ORB/FLOW  : {c.orb_conf:.2f}/{c.flow_conf:.2f}",f"MAP VER   : {r['global_map_version']}",f"REPLANS   : {r['replans']}",f"MPC COST  : {r['mpc_cost']:.1f}",f"COLLISION : {r['collision_time']}",f"TARGET    : {r['distance_to_target']}",f"RECOVERY  : {r['recovery']['active']}"]
        y=25
        for s in lines:cv2.putText(img,s,(x0+12,y),cv2.FONT_HERSHEY_SIMPLEX,.44,(235,235,235),1);y+=20
        y+=5;cv2.putText(img,'TASKS',(x0+12,y),cv2.FONT_HERSHEY_SIMPLEX,.44,(235,235,235),1);y+=20
        for t in r['tasks'][:6]:cv2.putText(img,f'{t.kind:<8} {t.score:6.1f} c={t.confidence:.2f}',(x0+12,y),cv2.FONT_HERSHEY_SIMPLEX,.4,(205,205,205),1);y+=18
        return img
