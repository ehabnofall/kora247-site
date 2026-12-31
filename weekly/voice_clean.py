"""BOBOS's voice as a studio podcast (he approved the sound 31 Dec 2026): python3 voice_clean.py in out.wav
room echo out (nara_wpe) -> tone -> noise out (DeepFilterNet 0.5.6) -> compression -> -16 LUFS. Never afftdn: it muffled him.
Needs: pip nara_wpe soundfile; cache/bin/deep-filter = github Rikorose/DeepFilterNet releases v0.5.6 deep-filter-0.5.6-x86_64-unknown-linux-musl (fetched when missing). Timing is kept, so old map.json files still fit."""
import os,subprocess,sys,tempfile
H=os.path.dirname(os.path.abspath(__file__));DF=H+'/cache/bin/deep-filter'
EQ='equalizer=f=130:t=q:w=0.9:g=2.5,equalizer=f=400:t=q:w=1:g=-3,equalizer=f=1500:t=q:w=0.8:g=4,equalizer=f=3300:t=q:w=0.9:g=4,highshelf=f=6500:g=6,volume=-4dB'
DY='agate=threshold=-42dB:ratio=2:range=0.12:attack=4:release=180:knee=6,deesser=i=0.3,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:knee=6:makeup=2,acompressor=threshold=-14dB:ratio=3:attack=3:release=70:makeup=1.5,aexciter=amount=0.8:freq=7500:ceil=15000'
def ff(*a):return subprocess.run(['ffmpeg','-y','-hide_banner',*a],check=True,capture_output=True,text=True).stderr
def clean(src,dst,sr=44100):
    import soundfile as sf
    from nara_wpe.wpe import wpe
    from nara_wpe.utils import stft,istft
    if not os.path.exists(DF):
        os.makedirs(os.path.dirname(DF),exist_ok=True);subprocess.run(['curl','-fsSL','-o',DF,'https://github.com/Rikorose/DeepFilterNet/releases/download/v0.5.6/deep-filter-0.5.6-x86_64-unknown-linux-musl'],check=True)
    os.chmod(DF,0o755)
    with tempfile.TemporaryDirectory() as t:
        ff('-i',src,'-af','highpass=f=70','-ac','1','-ar','48000','-c:a','pcm_s16le',t+'/a.wav')
        a,r=sf.read(t+'/a.wav');Y=stft(a[None],size=1024,shift=256).transpose(2,0,1)
        b=istft(wpe(Y,taps=12,delay=3,iterations=3).transpose(1,2,0),size=1024,shift=256)[0][:len(a)];sf.write(t+'/w.wav',b,r,subtype='PCM_16')
        ff('-i',t+'/w.wav','-af',EQ,'-c:a','pcm_s16le',t+'/e.wav');subprocess.run([DF,'-D','--pf','-o',t+'/d',t+'/e.wav'],check=True,capture_output=True)
        ff('-i',t+'/d/e.wav','-af',DY,t+'/c.wav');I=float([l for l in ff('-i',t+'/c.wav','-af','ebur128','-f','null','-').splitlines() if ' I: ' in l][-1].split()[1])
        ff('-i',t+'/c.wav','-af',f'volume={-16-I}dB,alimiter=limit=0.84:level=0','-ac','1','-ar',str(sr),'-c:a','pcm_s16le',dst)
if __name__=='__main__':clean(sys.argv[1],sys.argv[2])
