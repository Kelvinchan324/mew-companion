"""Mew Q13. No hardware is opened unless --live or --read is selected."""
import argparse, collections, contextlib, json, math, time, sys

def clip(x, lim=1):
    return min(lim,max(-lim,x))

class Brain:
    def __init__(self):
        self.last=None
        self.seen=-100
        self.x=self.y=self.vx=self.vy=self.size=0.
        self.events=collections.deque()
        self.mode='idle'
        self.end=self.start=self.next_event=0
        self.pos=[0.,0.,0.]
        self.floor=.006
        self.loud=0
        self.last_noise=-100
        self.muted=False
        # Session-only estimate of what follows an audible cue.
        self.trials=0
        self.nods=0
        self.cue=None

    def respond(self,t,event,duration):
        if event in ('listen','greet'):
            self.cue=t
        elif event=='nod back' and self.cue is not None:
            if .2<t-self.cue<=3.2:
                self.trials+=1
                self.nods+=1
            self.cue=None
        self.mode=event
        self.start=t
        self.end=t+duration
        self.next_event=self.end+.65
        self.events.clear()

    def step(self,t,face=None,rms=0.,word=''):
        """face is normalized image x right, y up, width fraction or None."""
        dt=.05 if self.last is None else max(.001,min(.12,t-self.last))
        self.last=t
        if word in ('stop','rest'):
            self.muted=True
            self.cue=None
            self.events.clear()
            self.end=t
        if word in ('hello','wake up','mew'):
            self.muted=False
        if self.muted:
            self.pos=[p+clip(-p,dt*10) for p in self.pos]
            return 'rest',tuple(self.pos)
        loud=rms>max(.018,3.1*self.floor)
        self.floor+=min(1,dt*.65)*(min(rms,2*self.floor)-self.floor)
        self.floor=max(.002,self.floor)
        self.loud=self.loud+dt if loud else 0.
        if face is not None:
            x,y,w=face
            gap=t-self.seen
            if gap>.38 or abs(x-self.x)>.6:
                self.x,self.y,self.size=x,y,w
                self.vx=self.vy=0.
                self.events.clear()
            else:
                # Capped velocity lead on a fixed camera. Discard stale samples.
                a=1-math.exp(-max(.001,gap)/.105)
                dx=a*(x-self.x);dy=a*(y-self.y)
                self.x+=dx;self.y+=dy
                self.vx=.65*self.vx+.35*clip(dx/max(.02,gap),1.4)
                self.vy=.65*self.vy+.35*clip(dy/max(.02,gap),1.)
                self.size+=a*(w-self.size)
            self.seen=t
            self.events.append((t,x,y,w))
            while self.events and t-self.events[0][0]>.85:self.events.popleft()
        present=t-self.seen<.36
        if self.cue is not None and t-self.cue>3.2:
            self.trials+=1
            self.cue=None
        if t>=self.end:self.mode='follow' if present else 'idle'
        if word in ('hello','wake up','mew','yes'):
            self.respond(t,'greet',.95)
        elif t>=self.next_event:
            if face is not None and len(self.events)>=4:
                t0,x0,y0,w0=self.events[0]
                dip=min(e[2] for e in self.events)
                if t-t0>.25 and min(y0,y)-dip>.115 and abs(x-x0)<.16:
                    self.respond(t,'nod back',.77)
                elif w>1.25*w0 and w-w0>.045:
                    self.respond(t,'curious',1.1)
            if self.loud>=.09 and t-self.last_noise>2.4 and t>=self.next_event:
                self.respond(t,'listen',.98)
                self.last_noise=t
        lead=.15 if face is not None else 0
        self.pred=(clip(self.x+clip(lead*self.vx,.12)),clip(self.y+clip(lead*self.vy,.09)))
        if present:
            yaw=-17*self.pred[0];pitch=5*self.pred[1];roll=0.
        else:
            yaw=0.;pitch=.43*math.sin(t*1.55);roll=0.
        phase=(t-self.start)/max(.001,self.end-self.start)
        if self.mode in ('nod back','greet'):pitch-=3.4*math.sin(math.pi*phase)**2
        if self.mode=='listen':roll=4.;pitch+=1.
        if self.mode=='curious':roll=-4.;pitch+=1.5
        # Anticipate with a small tilt, never claim a nod without observing it.
        if (present and self.mode=='follow' and self.cue is not None
            and self.trials>=3 and (self.nods+1)/(self.trials+2)>=.75):
            self.mode='expect nod'
            roll=2.
        target=[clip(pitch,6),clip(yaw,18),clip(roll,5)]
        self.pos=[p+clip((v-p)*(1-math.exp(-dt/.13)),speed*dt)
                  for p,v,speed in zip(self.pos,target,[13,24,12])]
        return self.mode,tuple(self.pos)

def demo():
    for k in range(220):
        t=k*.05
        face=None if t<1 or t>=9 else (.27*math.sin(t*1.5),-.21 if 3<t<3.35 else 0,.22 if t<5.6 else .32)
        yield t,face,.08 if 1.1<t<1.45 else .003,'hello' if k==155 else ''

def live(args):
    import cv2,numpy as np,sounddevice as sd,queue
    cv2.setNumThreads(2)
    from pathlib import Path
    roots=[getattr(getattr(cv2,'data',None),'haarcascades','.'),'/usr/share/opencv4/haarcascades']
    cascade=next((Path(d)/'haarcascade_frontalface_default.xml' for d in roots if (Path(d)/'haarcascade_frontalface_default.xml').is_file()),None)
    if cascade is None:raise RuntimeError('Install OpenCV frontal face data')
    classifier=cv2.CascadeClassifier(str(cascade))
    if classifier.empty():raise RuntimeError('Missing OpenCV frontal face cascade')
    q=queue.Queue(12)
    def audio(data,frames,stamp,status):
        try:q.put_nowait(bytes(data))
        except queue.Full:pass
    rec=None
    if args.vosk:
        from vosk import Model,KaldiRecognizer
        rec=KaldiRecognizer(Model(args.vosk),16000,json.dumps(['mew','hello','yes','wake up','rest','stop','[unk]']))
    cam=cv2.VideoCapture(int(args.camera)) if args.camera.isdigit() else cv2.VideoCapture(args.camera,cv2.CAP_GSTREAMER)
    try:
        if not cam.isOpened():raise RuntimeError('Camera unavailable. Check CSI pipeline or USB index.')
        cam.set(cv2.CAP_PROP_BUFFERSIZE,1)
        prev=None
        with sd.RawInputStream(samplerate=16000,blocksize=800,channels=1,dtype='int16',device=args.mic,callback=audio):
            while True:
                ok,img=cam.read()
                if not ok:raise RuntimeError('Camera stream lost')
                if args.rotate:img=np.rot90(img,args.rotate//90).copy()
                h,w=img.shape[:2]
                gray=cv2.equalizeHist(cv2.cvtColor(cv2.resize(img,(360,round(h*360/w))),cv2.COLOR_BGR2GRAY))
                h,w=gray.shape
                boxes=classifier.detectMultiScale(gray,1.14,5,minSize=(36,36))
                faces=[(2*(x+a*.5)/w-1,1-2*(y+b*.5)/h,a/w) for x,y,a,b in boxes]
                face=max(faces,key=lambda f:f[2]-(.6*math.dist(f[:2],prev[:2]) if prev else 0),default=None)
                prev=face
                rms=0.;word=''
                for _ in range(q.qsize()):
                    block=q.get_nowait()
                    rms=max(rms,float(np.sqrt(np.mean((np.frombuffer(block,dtype=np.int16).astype(float)/32768)**2))))
                    if rec and rec.AcceptWaveform(block):
                        word=json.loads(rec.Result()).get('text','').strip()
                yield time.monotonic(),face,rms,word
    finally:cam.release()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--live',action='store_true')
    p.add_argument('--camera',default='0')
    p.add_argument('--mic',type=int)
    p.add_argument('--rotate',type=int,choices=[0,90,180,270],default=0)
    p.add_argument('--vosk',help='Optional local English Vosk model directory')
    p.add_argument('--arm',metavar='CALIBRATION_JSON')
    p.add_argument('--read',metavar='CALIBRATION_JSON')
    args=p.parse_args()
    if args.read or args.arm:
        from drive import Drive
        if args.read:
            with Drive(args.read,False) as d:print(d.positions())
            return
        if not args.live:p.error('No hardware output for simulated inputs')
    brain=Brain()
    stream=live(args) if args.live else demo()
    with contextlib.closing(stream),contextlib.ExitStack() as stack:
        drive=None;previous=None
        for t,f,level,word in stream:
            mode,pos=brain.step(t,f,level,word)
            if args.arm:
                if drive is None:
                    drive=stack.enter_context(Drive(args.arm,True))
                    t=time.monotonic()
                drive.move(pos)
            if mode!=previous or args.live:
                print(json.dumps(dict(time=round(t,2),mode=mode,pitch=round(pos[0],2),yaw=round(pos[1],2),roll=round(pos[2],2),face=f is not None,rms=round(level,4))),flush=True)
            previous=mode

if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:pass
