from enum import Enum
class Status(Enum):SUCCESS=1;FAILURE=2;RUNNING=3
class Node:
    def tick(self,ctx):raise NotImplementedError
class Selector(Node):
    def __init__(self,*c):self.c=c
    def tick(self,ctx):
        for n in self.c:
            s=n.tick(ctx)
            if s!=Status.FAILURE:return s
        return Status.FAILURE
