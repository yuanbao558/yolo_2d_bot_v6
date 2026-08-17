from navigation.actions import Action
class SimulatorController:
    def __init__(self,w):self.w=w
    def apply(self,a,dt):
        if a==Action.LEFT:self.w.move(-1,dt)
        elif a==Action.RIGHT:self.w.move(1,dt)
        elif a==Action.JUMP:self.w.jump()
        elif a==Action.TRANSFER:self.w.transfer()
class OSKeyboardController:
    def __init__(self,dry_run=True):self.dry_run=dry_run;self.key=None;self.kb=None
    def apply(self,a):
        if self.dry_run:return
        from pynput.keyboard import Controller
        if self.kb is None:self.kb=Controller()
        if self.key:self.kb.release(self.key);self.key=None
        k='a' if a==Action.LEFT else 'd' if a==Action.RIGHT else ' ' if a==Action.JUMP else 'e' if a==Action.TRANSFER else None
        if k:self.kb.press(k);self.key=k
    def stop(self):
        if self.dry_run or not self.kb:return
        if self.key:self.kb.release(self.key);self.key=None
