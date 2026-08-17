from behavior.core import Node,Status
class Pause(Node):
    def tick(self,c):
        if c['paused']:c['action']=c['actions'].STOP;return Status.RUNNING
        return Status.SUCCESS
class Recovery(Node):
    def tick(self,c):
        if c['recovery']:c['action']=c['actions'].LEFT if c['recovery_dir']<0 else c['actions'].RIGHT;return Status.RUNNING
        return Status.SUCCESS
class PredictiveFollow(Node):
    def tick(self,c):
        if c['player'] is None:return Status.FAILURE
        c['action']=c['mpc_action'];return Status.RUNNING
class Explore(Node):
    def tick(self,c):
        if c['target'] is None:c['action']=c['actions'].RIGHT;return Status.RUNNING
        return Status.SUCCESS
