class MapStitcher:
    def __init__(self,c,local,global_map): self.local=local; self.global_map=global_map
    def update(self,agent,obstacles,shape): self.local.update(agent,obstacles,shape); self.global_map.stitch_local(self.local,agent); return self.global_map
