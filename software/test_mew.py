import unittest,random,math,sys,tempfile,types,json,time
from unittest.mock import patch
from pathlib import Path
from mew import Brain,demo
from drive import *
class Tests(unittest.TestCase):
    def test_events(self):
        b=Brain()
        modes={b.step(*frame)[0] for frame in demo()}
        self.assertEqual(modes,{'idle','follow','curious','listen','nod back','greet'})
    def test_lead(self):
        b=Brain()
        for i in range(10):b.step(i*.05,(i*.02,0,.2))
        self.assertGreater(b.pred[0],.18)
        self.assertLessEqual(b.pred[0]-b.x,.12)
        self.assertEqual(b.step(2)[0],'idle')
    def test_sounds(self):
        b=Brain()
        self.assertNotEqual(b.step(0,None,.4)[0],'listen')
        self.assertEqual(b.step(.05,None,.4)[0],'listen')
    def test_rest(self):
        b=Brain();b.step(0,word='stop')
        self.assertEqual(b.step(2,(1,1,1),.7)[0],'rest')
        self.assertEqual(b.step(3,word='wake up')[0],'greet')
    def test_adaptation(self):
        b=Brain()
        for k in range(4):
            base=5*k
            b.step(base,(0,0,.22),word='hello')
            for i in range(1,29):
                mode,_=b.step(base+i*.05,(0,0,.22))
            self.assertEqual(mode,'follow' if k<3 else 'expect nod')
            for i in range(29,43):
                b.step(base+i*.05,(0,-.19 if i<35 else 0,.22))
        self.assertEqual((b.nods,b.trials),(4,4))
        b.step(20,(0,0,.22),word='hello')
        b.step(24,(0,0,.22))
        self.assertEqual((b.nods,b.trials),(4,5))
    def test_limits(self):
        rng=random.Random(8);b=Brain();p=(0,0,0)
        for i in range(4000):
            _,q=b.step(i*.05,(rng.uniform(-1,1),rng.uniform(-1,1),rng.random()),rng.random()*.12)
            for x,y,r,m in zip(p,q,[13,24,12],[6,18,5]):
                self.assertLessEqual(abs(x-y),.05*r+.0001)
                self.assertLessEqual(abs(y),m)
            p=q
    def test_reject(self):
        with self.assertRaises(RuntimeError):Drive('calibration.example.json',True)
        with self.assertRaises(RuntimeError):checked(bytes(7),1,1)
        with self.assertRaises(RuntimeError):checked(packet(1,4,[0]),1,1)
    def test_mock(self):
        writes=[]
        class Bus:
            def __init__(self,*args,**kw):pass
            def reset_input_buffer(self):pass
            def write(self,p):
                i,_,op,r=p[2:6];data=[]
                if op==3:writes.append((i,r,p[6:-1]))
                else:data=[0,8,0,0,0,0,74,28] if r==56 else [0]
                self.reply=packet(i,0,data)
            def read(self,n):return self.reply
            def close(self):pass
        c={k:dict(id=i+1,min=2020,max=2076,zero=2048,sign=1) for i,k in enumerate(AXES)}
        c.update(port='mock',bench_verified=True)
        self.assertEqual(goal(c['yaw'],90),2076)
        with tempfile.TemporaryDirectory() as td,patch.dict(sys.modules,serial=types.SimpleNamespace(Serial=Bus)):
            path=Path(td)/'test.json';path.write_text(json.dumps(c))
            with Drive(path,False) as d:d.positions()
            self.assertFalse(writes)
            with Drive(path,True) as d:
                d.last-=.06;d.move((4,-5,4))
                self.assertTrue(2048<d.old['pitch']<=2062)
                d.last-=1
                self.assertTrue(d.stop.wait(1))
            self.assertEqual([w[1:] for w in writes[-3:]],[(40,bytes([0]))]*3)
if __name__=='__main__':unittest.main(verbosity=2)
