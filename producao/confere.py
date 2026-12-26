"""Confere os videos prontos: tamanho, duracao, volume, quadros pretos e parados, e uma folha com 24 instantes.  uso: confere.py pasta_das_folhas video.mp4 ..."""
import subprocess,sys,re,os
from concurrent.futures import ThreadPoolExecutor as P
def ff(*a):return subprocess.run(['ffmpeg','-hide_banner','-nostats',*a],capture_output=True,text=True).stderr
def um(f):
    i=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames:format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split();d=float(i[-1])
    e=ff('-i',f,'-vf','scale=270:-2,blackdetect=d=0.05:pix_th=0.05,freezedetect=n=0.0005:d=0.4','-af','ebur128=peak=true','-f','null','-')
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1];K=re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]
    ff('-y','-i',f,'-vf',f'fps=24/{d:.3f},scale=180:-2,tile=12x2','-frames:v','1',f'{sys.argv[1]}/{os.path.basename(f)[:-4]}.jpg')
    return f'{os.path.basename(f)}: {" ".join(i)} | {I} LUFS pico {K} | preto {re.findall(r"black_start:([\d.]+)",e)} | parado {re.findall(r"freeze_start: ([\d.]+)",e)} | {os.path.getsize(f)/1e6:.1f} MB'
with P(3) as p:print(*p.map(um,sys.argv[2:]),sep='\n')
