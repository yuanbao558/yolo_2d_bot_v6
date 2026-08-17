import csv
from pathlib import Path
from datetime import datetime
class TrajectoryLogger:
    def __init__(self):self.enabled=False;self.file=None;self.writer=None
    def _start(self):
        Path('outputs').mkdir(exist_ok=True);p=datetime.now().strftime('outputs/v6_%Y%m%d_%H%M%S.csv');self.file=open(p,'w',newline='',encoding='utf-8');self.writer=csv.writer(self.file);self.writer.writerow(['frame','time','action','behavior','cam_x','cam_y','cam_conf','map_ver','replans','mpc_cost','collision','target_distance','recovery'])
    def record(self,r):
        if not self.enabled:return
        if self.writer is None:self._start()
        c=r['camera'];self.writer.writerow([r['frame'],r['timestamp'],r['action'].value,r['behavior_status'],c.x,c.y,c.confidence,r['global_map_version'],r['replans'],r['mpc_cost'],r['collision_time'],r['distance_to_target'],r['recovery']['active']]);self.file.flush()
    def close(self):
        if self.file:self.file.close()
        self.file=None;self.writer=None
