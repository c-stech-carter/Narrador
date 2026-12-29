from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
from engine import render
import subprocess, imageio_ffmpeg
def testar(pasta):
    for voz in ('pf_dora','pm_alex','pm_santa'):
        out=Path(pasta)/voz
        marks=render('Que bom ter você por aqui!\nVamos tomar um café?',voz,.94,.55,.001,out,lambda i,n:None,Event())
        assert len(marks)==3 and marks[-1]>1
        for ext in ('mp3','m4b'):
            subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-xerror','-i',str(out/('Leitura.'+ext)),'-f','null','-'],check=True)
        print(voz,marks[-1],flush=True)
if __name__=='__main__':
    with TemporaryDirectory() as pasta: testar(pasta)
