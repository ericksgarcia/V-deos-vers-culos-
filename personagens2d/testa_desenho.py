"""Desenha todos os movimentos com os 3 personagens em varios angulos; acusa erro ou desenho que some. uso: testa_desenho.py parte total"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from movimentos import *
a,n=int(sys.argv[1]),int(sys.argv[2]);A=[0,20,35,60,90,115,118,150,180,215,270,325];er=0;m=0
for i,(nome,f,d) in enumerate(LISTA):
    if i%n!=a:continue
    for k in range(6):
        q=dict(f(d*(k+.5)/6));q.setdefault('vel',0.);q['volta']=A[(i*5+k*7)%12]
        for F in(JESUS,HOMEM,MULHER)[(k+i)%3:][:1]:
            m+=1;s=skia.Surface(600,460);c=s.getCanvas();c.translate(300,360);c.scale(.4,.4)
            try:
                desenhar(c,q,F,1);v=(s.toarray()[...,3]>0).mean()
                if not .015<v<.6:er+=1;print(nome,q['volta'],'area',round(float(v),2))
            except Exception as x:er+=1;print('ERRO',nome,q['volta'],repr(x)[:120])
print('parte',a,':',m,'desenhos,',er,'falhas')
