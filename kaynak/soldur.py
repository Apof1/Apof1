# Fades the sunset photo toward black with a warm tint (so the sun stays amber, not grey). Writes both covers.
import os
import numpy as np
from PIL import Image
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','foto'); BG=np.array([11,15,20.])
def soldur(im,stops):
    a=np.asarray(im.convert('RGB'),float); g=a.mean(2,keepdims=True); a=g+(a-g)*.75
    a*=np.array([1,.84,.62]); x=np.linspace(0,1,a.shape[1]); k=np.interp(x,*zip(*stops))[None,:,None]
    return Image.fromarray(np.clip(BG*(1-k)+a*k,0,255).astype('uint8'))
b=Image.open(os.path.join(F,'orijinal','drone-gunbatimi.jpg')); w,h=b.size
def kes(y,oran): t=int(y*h); return b.crop((0,t,w,t+int(w*oran)))
soldur(kes(.478,.3),[(0,.08),(.3,.25),(.5,.72),(.68,.6),(1,.38)]).save('kapak.jpg',quality=86,optimize=True)
soldur(kes(.487,.25).resize((1584,396),Image.LANCZOS),[(0,.15),(.28,.32),(.5,.75),(.7,.6),(1,.36)]).save(os.path.join(F,'kapak-medusa-siyah.jpg'),quality=95)
