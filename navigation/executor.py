import time
from collections import deque
from navigation.actions import Action
class NavigationExecutor:
    def __init__(self,c,coords,camera,fusion,local_grid,global_map,stitcher,predictor,collision,priority,grid_astar,mpc):
        self.c=c;self.coords=coords;self.camera=camera;self.fusion=fusion;self.local_grid=local_grid;self.global_map=global_map;self.stitcher=stitcher;self.predictor=predictor;self.collision=collision;self.priority=priority;self.grid_astar=grid_astar;self.mpc=mpc;self.actions=Action;self.frame=0;self.replans=0;self.path=[];self.last_plan=-999;self.force_relocalize=False;self.hist=deque(maxlen=100)
    def player(self,t):
        ps=[x for x in t if x['label']=='player'];return max(ps,key=lambda x:x.get('fused_confidence',x['confidence']),default=None)
    def prepare(self,frame,detections,dt,map_name):
        self.frame+=1;pose=self.camera.update(frame,self.force_relocalize);self.force_relocalize=False;self.coords.update_camera(pose);tracks=self.fusion.update(detections);pl=self.player(tracks);agent=self.coords.screen_to_world(pl['center']) if pl else type('P',(),{'x':self.coords.cam_x+self.c.width/2,'y':self.coords.cam_y+self.c.height/2})()
        motions=self.predictor.update(tracks,self.frame);predictions=[];obs=[]
        for d,vx,vy in motions:
            pts=self.predictor.predict(d,vx,vy)
            if d['label']=='obstacle':obs.append(pts)
            if d['label'] in ('target','portal','obstacle'):predictions.append((d['label'],pts))
        self.local_grid.update((agent.x,agent.y),[type('O',(),{'center':d['center']})() for d in tracks if d['label']=='obstacle'],frame.shape);self.global_map.stitch_local(self.local_grid,(agent.x,agent.y))
        task,tasks=self.priority.choose(tracks,pl);goal=self.coords.screen_to_world(task.center) if task else None
        if task and (not self.path or self.frame-self.last_plan>=self.c.global_replan_every):self.path=self.grid_astar.plan(self.global_map,(agent.x,agent.y),(goal.x,goal.y),80);self.last_plan=self.frame;self.replans+=1
        refs=[self.coords.world_to_screen_px(p) for p in self.path] or ([task.center] if task else []);mpc=self.mpc.solve(pl,refs,[[self.coords.world_to_screen_px(p) for p in q] for q in obs],self.collision);coll=self.collision.time_to_collision(mpc.predicted_path,[[self.coords.world_to_screen_px(p) for p in q] for q in obs]);self.hist.append((time.time(),pl['center'] if pl else None));recovery={'active':False,'direction':-1}
        if len(self.hist)>=8 and self.hist[-1][1] and self.hist[0][1]:
            d=((self.hist[-1][1][0]-self.hist[0][1][0])**2+(self.hist[-1][1][1]-self.hist[0][1][1])**2)**.5;recovery={'active':d<self.c.stuck_distance_px,'direction':-1 if pl and pl['center'][0]>self.c.width/2 else 1}
        arrived=bool(task and pl and ((pl['center'][0]-task.center[0])**2+(pl['center'][1]-task.center[1])**2)**.5<=self.c.waypoint_tolerance_px)
        base=Action.TRANSFER if arrived and task.kind=='portal' else (Action.LEFT if mpc.action<0 else Action.RIGHT if mpc.action>0 else Action.STOP)
        return {'frame':self.frame,'timestamp':time.time(),'map_name':map_name,'tracks':tracks,'player':pl,'target':{'center':task.center,'id':task.id,'kind':task.kind} if task else None,'tasks':tasks,'camera':pose,'reference_screen':refs,'global_path':self.path,'mpc_action':base,'mpc_sequence':mpc.sequence,'mpc_cost':mpc.cost,'mpc_predicted_path':mpc.predicted_path,'collision_time':coll,'collision_predictions':[[self.coords.world_to_screen_px(p) for p in q] for q in obs],'predictions':[(k,[self.coords.world_to_screen_px(p) for p in q]) for k,q in predictions],'recovery':recovery,'global_map_version':self.global_map.version,'replans':self.replans,'distance_to_target':None if not task else ((goal.x-agent.x)**2+(goal.y-agent.y)**2)**.5,'action':base,'behavior_status':'TICK','actions':self.actions,'local_grid':self.local_grid,'player_world':(agent.x,agent.y)}
