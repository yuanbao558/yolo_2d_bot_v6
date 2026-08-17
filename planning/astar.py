import heapq,math
class GridAStar:
    def __init__(self,c):self.c=c
    def plan(self,g,start,goal,max_nodes=80):
        s=g.world_to_cell(start); t=g.world_to_cell(goal); q=[(0,s)]; came={s:None}; cost={s:0}
        for _ in range(max_nodes*60):
            if not q:break
            _,cur=heapq.heappop(q)
            if cur==t:break
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                n=(cur[0]+dx,cur[1]+dy); wx=g.cell_to_world(n)
                if g.is_blocked(wx):continue
                nc=cost[cur]+math.hypot(dx,dy)
                if n not in cost or nc<cost[n]:cost[n]=nc;heapq.heappush(q,(nc+math.dist(n,t),n));came[n]=cur
        if t not in came:return []
        p=[];n=t
        while n is not None:p.append(g.cell_to_world(n));n=came[n]
        p.reverse(); step=max(1,len(p)//max_nodes); return p[::step]
