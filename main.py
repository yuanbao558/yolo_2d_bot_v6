import argparse,time,cv2
from pathlib import Path
from config import AppConfig
from controller.keyboard import SimulatorController,OSKeyboardController
from logging_v6.trajectory_logger import TrajectoryLogger
from ui.visualizer import Visualizer

def build(c):
 from behavior.tree import BehaviorTree
 from mapping.coordinates import CoordinateSystem
 from mapping.local_grid import LocalOccupancyGrid
 from mapping.global_map import GlobalOccupancyMap
 from mapping.map_stitcher import MapStitcher
 from planning.prediction import MotionPredictor
 from planning.collision import CollisionForecaster
 from planning.priority import PriorityManager
 from planning.astar import GridAStar
 from planning.mpc import DiscreteMPC
 from vision.fusion import DetectionFusion
 from vision.pose.orb_localizer import ORBLocalizer
 from vision.pose.optical_flow import OpticalFlowLocalizer
 from vision.pose.camera_fusion import CameraPoseFusion
 coords=CoordinateSystem(c);lg=LocalOccupancyGrid(c);gm=GlobalOccupancyMap(c);st=MapStitcher(c,lg,gm);fusion=DetectionFusion(c);cam=CameraPoseFusion(c,ORBLocalizer(c),OpticalFlowLocalizer(c));pred=MotionPredictor(c);coll=CollisionForecaster(c);prio=PriorityManager(c);astar=GridAStar(c);mpc=DiscreteMPC(c)
 from navigation.executor import NavigationExecutor
 return BehaviorTree(NavigationExecutor(c,coords,cam,fusion,lg,gm,st,pred,coll,prio,astar,mpc))

def loop(c,cap,detector,title,world=None):
 agent=build(c);ctrl=SimulatorController(world) if world else OSKeyboardController(dry_run=True);vis=Visualizer(c);log=TrajectoryLogger();last=time.perf_counter()
 while True:
  now=time.perf_counter();dt=min(now-last,.05);last=now
  frame=world.render() if world else cap.read()[1]
  if frame is None:break
  ds=detector.detect(frame,world) if world else detector.track(frame)
  r=agent.tick(frame,ds,dt,world.map_name if world else 'CAMERA_0');ctrl.apply(r['action'],dt) if world else ctrl.apply(r['action']);log.record(r);img=vis.render(frame,r,1/max(dt,1e-6));cv2.imshow(title,img);k=cv2.waitKey(c.frame_delay_ms)&255
  if k==27:break
  if k==32:agent.paused=not agent.paused
  if k in (ord('d'),ord('D')):vis.show_panel=not vis.show_panel
  if k in (ord('g'),ord('G')):vis.show_path=not vis.show_path
  if k in (ord('f'),ord('F')):agent.executor.force_relocalize=True
  if k in (ord('s'),ord('S')):vis.save_frame(img)
  if k in (ord('l'),ord('L')):log.enabled=not log.enabled
 ctrl.stop();log.close()
 if cap:cap.release()
 cv2.destroyAllWindows()

def main():
 p=argparse.ArgumentParser();p.add_argument('--mode',choices=['sim','yolo'],default='sim');p.add_argument('--model',default='models/best.pt');p.add_argument('--source',default='0');p.add_argument('--tracker',default='botsort.yaml');a=p.parse_args();c=AppConfig()
 if a.mode=='sim':
  from simulator.world import SimWorld
  from vision.sim_detector import SimDetector
  w=SimWorld(c);loop(c,None,SimDetector(),c.title,w)
 else:
  from vision.tracker import YOLOTracker
  cap=cv2.VideoCapture(int(a.source) if str(a.source).isdigit() else a.source)
  if not cap.isOpened():raise RuntimeError(f'无法打开视频源: {a.source}')
  loop(c,cap,YOLOTracker(a.model,a.tracker,c.detection_confidence,c.detection_iou),'YOLO 2D Bot V6 - YOLO Mode')
if __name__=='__main__':main()
