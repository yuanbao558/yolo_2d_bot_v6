from dataclasses import dataclass
@dataclass
class Task: id:str; kind:str; center:tuple; score:float; confidence:float
class PriorityManager:
    def __init__(self,c): self.c=c
    def choose(self,ds,player):
        if player is None:return None,[]
        px,py=player['center']; out=[]
        for d in ds:
            if d['label'] not in ('portal','target'):continue
            dist=((d['center'][0]-px)**2+(d['center'][1]-py)**2)**.5; q=d.get('fused_confidence',d['confidence']); base=140 if d['label']=='portal' else 100; out.append(Task(f"{d['label']}:{d.get('id')}",d['label'],d['center'],base+30*q-.05*dist,q))
        out.sort(key=lambda t:t.score,reverse=True); return (out[0] if out else None),out
