class DetectionFusion:
    def __init__(self,c): self.c=c; self.ema={}
    def update(self,ds):
        out=[]
        for d in ds:
            k=(d['label'],d.get('id','a')); q=float(d.get('confidence',0))
            self.ema[k]=q if k not in self.ema else self.c.fusion_alpha*q+(1-self.c.fusion_alpha)*self.ema[k]
            x=dict(d); x['fused_confidence']=self.ema[k]
            if x['fused_confidence']>=self.c.fused_conf_threshold: out.append(x)
        return out
