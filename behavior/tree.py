from behavior.core import Selector
from behavior.nodes import Pause,Recovery,PredictiveFollow,Explore
class BehaviorTree:
    def __init__(self,executor):self.executor=executor;self.paused=False;self.tree=Selector(Pause(),Recovery(),PredictiveFollow(),Explore())
    def tick(self,frame,detections,dt,map_name):
        r=self.executor.prepare(frame,detections,dt,map_name);ctx=dict(r);ctx.update({'paused':self.paused,'actions':self.executor.actions,'recovery':r['recovery']['active'],'recovery_dir':r['recovery']['direction']});s=self.tree.tick(ctx);r['action']=ctx['action'];r['behavior_status']=s.name;return r
