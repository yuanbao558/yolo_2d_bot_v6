import cv2,numpy as np
class SimWorld:
    def __init__(self,c):self.width=c.width;self.height=c.height;self.map_name='SIM_A';self.x=100.;self.y=600.;self.vy=0.;self.on_ground=True;self.camera_x=0.;self.platforms={'SIM_A':[(40,360,625),(430,700,520),(770,980,420),(1060,1350,315),(1420,1720,220)],'SIM_B':[(50,340,635),(410,640,540),(760,1000,450),(1090,1360,350),(1430,1710,255)]};self.portal={'SIM_A':(1600,175),'SIM_B':(1600,210)};self.obstacles=[[560.,455.,40.,65.,80.],[910.,350.,42.,75.,-50.]];self.targets=[[820.,330.,70.]]
    def move(self,d,dt):self.x=max(20,min(1680,self.x+d*340*dt))
    def jump(self):
        if self.on_ground:self.vy=-720;self.on_ground=False
    def transfer(self):self.map_name='SIM_B' if self.map_name=='SIM_A' else 'SIM_A';self.x=100;self.y=595;self.vy=0;self.on_ground=True;self.camera_x=0
    def physics(self,dt):
        for o in self.obstacles:o[0]+=o[4]*dt; o[4]*=-1 if o[0]<450 or o[0]>1050 else 0
        for t in self.targets:t[0]+=t[2]*dt
        if not self.on_ground:
            self.vy+=1700*dt;self.y+=self.vy*dt
            for x1,x2,py in self.platforms[self.map_name]:
                if x1-20<=self.x<=x2+20 and py-55<=self.y<=py+30 and self.vy>=0:self.y=py-35;self.vy=0;self.on_ground=True;break
            if self.y>850:self.x=100;self.y=595;self.vy=0;self.on_ground=True
    def render(self):
        self.physics(.025);desired=max(0,min(500,self.x-450));self.camera_x+=(desired-self.camera_x)*.14;img=np.zeros((self.height,self.width,3),np.uint8);img[:]=(27,31,40)
        for x in range(-100,self.width+200,80):cv2.line(img,(int(x-self.camera_x),80),(int(x-self.camera_x),self.height-80),(52,56,64),1)
        for x1,x2,py in self.platforms[self.map_name]:cv2.rectangle(img,(int(x1-self.camera_x),py),(int(x2-self.camera_x),py+18),(100,105,115),-1)
        for x,y,w,h,_ in self.obstacles:cv2.rectangle(img,(int(x-self.camera_x),int(y)),(int(x-self.camera_x+w),int(y+h)),(150,65,65),-1)
        for x,y,v in self.targets:cv2.circle(img,(int(x-self.camera_x),int(y)),20,(210,120,30),-1)
        px,py=self.portal[self.map_name];px=int(px-self.camera_x);cv2.circle(img,(px,py),40,(0,220,255),-1);cv2.circle(img,(px,py),46,(255,255,255),3)
        sx,sy=int(self.x-self.camera_x),int(self.y);cv2.circle(img,(sx,sy),30,(0,80,255),-1);cv2.rectangle(img,(sx-30,sy-30),(sx+30,sy+30),(255,255,255),2);cv2.putText(img,f'{self.map_name} cam={self.camera_x:.0f}',(25,50),cv2.FONT_HERSHEY_SIMPLEX,1,(240,240,240),2);return img
