# escreve o versiculo palavra por palavra: texto(img_bgr,[linhas],destaques,t,t0,passo,y,corpo)
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
def texto(img,linhas,ouro,t,t0,passo,y,tam,F='../Lora.ttf'):
    h,w=img.shape[:2];e=w/1080;f=ImageFont.truetype(F,int(tam*e));f.set_variation_by_axes([700]);im=Image.new('RGBA',(w,h));som=Image.new('L',(w,h));d=ImageDraw.Draw(im);ds=ImageDraw.Draw(som);sp=f.getlength(' ');k=0
    for i,l in enumerate(linhas):
        ps=l.split();L=[f.getlength(p) for p in ps];x=(w-sum(L)-sp*(len(ps)-1))/2
        for p,q in zip(ps,L):
            a=np.clip((t-t0-k*passo)/.22,0,1);a=a*a*(3-2*a);yy=y*e+i*tam*e*1.2+(1-a)*18*e
            if a>0:d.text((x,yy),p,font=f,fill=(*((255,205,110) if p.strip('?,;.') in ouro else (255,250,240)),int(255*a)));ds.text((x,yy),p,font=f,fill=int(255*a))
            x+=q+sp;k+=1
    s=cv2.GaussianBlur(np.array(som).astype(np.float32),(0,0),16*e)/255;o=np.array(im).astype(np.float32);r=img.astype(np.float32)*(1-.6*np.clip(s*1.6,0,1)[...,None]);A=o[...,3:]/255
    return np.clip(r*(1-A)+o[...,2::-1]*A,0,255).astype(np.uint8)
