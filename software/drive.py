"""Experimental single-turn HD-1910 adapter. No EEPROM writes. See commissioning guide."""
import time,threading,json,math,struct
from pathlib import Path
AXES=('pitch','yaw','roll')
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def packet(mid,op,args):
    body=bytes([mid,len(args)+2,op])+bytes(args)
    return b'\xff\xff'+body+bytes([(~sum(body))&255])
def checked(raw,mid,n):
    require(len(raw)==6+n and raw[:4]==bytes([255,255,mid,n+2]),'Missing or invalid bus reply')
    require(sum(raw[2:])%256==255 and not raw[4],'Servo fault or bad checksum')
    return raw[5:-1]
def validate(c,armed):
    ids=[c[k]['id'] for k in AXES]
    require(len(set(ids))==3 and all(type(i)==int and 1<=i<=253 for i in ids),'Set three verified unique IDs')
    if not armed:return
    require(c.get('bench_verified') is True,'Verify assembly, mode, sign, supply, cutoff and limits first')
    for k in AXES:
        a=c[k]
        require(all(type(a[j])==int for j in ('min','max','zero','sign')),'Missing calibration')
        require(0<a['min']<a['zero']<a['max']<4095 and a['sign'] in (-1,1),'Invalid single turn calibration')
def goal(a,degrees):
    require(math.isfinite(degrees),'Bad target')
    return max(a['min'],min(a['max'],a['zero']+round(degrees*4096/360)*a['sign']))
class Drive:
    def __init__(self,path,armed):
        self.c=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        validate(self.c,armed)
        self.armed=armed
        self.lock=threading.RLock()
        self.stop=threading.Event()
        self.enabled=[]
    def txn(self,k,op,data,n):
        i=self.c[k]['id']
        self.port.reset_input_buffer()
        self.port.write(packet(i,op,data))
        return checked(self.port.read(n+6),i,n)
    def read(self,k,r,n):
        return self.txn(k,2,[r,n],n)
    def write(self,k,r,p):
        self.txn(k,3,[r,*p],0)
    def positions(self):
        result={}
        for k in AXES:
            d=self.read(k,56,8)
            result[k]=dict(position=int.from_bytes(d[:2],'little'),volts=d[6]/10,temp=d[7])
            if self.armed:
                a=self.c[k]
                require(60<=d[6]<=82 and 0<d[7]<55,k+' supply or temperature')
                require(a['min']<=result[k]['position']<=a['max'],k+' outside limits')
        return result
    def setpoint(self,k,ticks):
        self.write(k,42,struct.pack('<HHH',ticks,0,150))
    def __enter__(self):
        import serial
        self.port=serial.Serial(self.c['port'],1000000,timeout=.04,write_timeout=.04)
        try:
            if self.armed:
                actual=self.positions()
                self.old={}
                for k in AXES:
                    n=actual[k]['position']
                    require(abs(n-self.c[k]['zero'])<=12,k+' must start near neutral')
                    require(self.read(k,33,1)==bytes([0]) and self.read(k,40,1)==bytes([0]),k+' check position mode and torque off')
                    self.old[k]=n
                for k in AXES:
                    self.enabled.append(k)
                    self.setpoint(k,self.old[k])
                    self.write(k,40,[1])
                self.last=time.monotonic()
                threading.Thread(target=self.watch,daemon=True).start()
            return self
        except BaseException:
            self.close()
            raise
    def move(self,angles):
        with self.lock:
            now=time.monotonic()
            require(not self.stop.is_set() and self.armed and now-self.last<.45,'Stale camera or drive stopped')
            if now-self.last<.04:return
            actual=self.positions()
            step=max(1,min(14,int(140*(now-self.last))))
            for k,x in zip(AXES,angles,strict=True):
                a=self.c[k];old=self.old[k]
                require(abs(old-actual[k]['position'])<48,k+' tracking error')
                dest=goal(a,x)
                self.old[k]=old+max(-step,min(step,dest-old))
                self.setpoint(k,self.old[k])
            self.last=now
    def watch(self):
        while not self.stop.wait(.05):
            with self.lock:
                if time.monotonic()-self.last>.45:self.close()
    def close(self):
        with self.lock:
            if self.stop.is_set():return
            self.stop.set()
            for k in self.enabled:
                try:self.write(k,40,[0])
                except Exception:print('Torque off not confirmed on',k,'use physical cutoff',flush=True)
            self.port.close()
    def __exit__(self,*exc):self.close()
