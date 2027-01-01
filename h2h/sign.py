"""python3 sign.py IN OUT CUT  -> IN up to CUT seconds, then OUR ending (end card of the news reels + voice outro). Every hand-made video goes through this (BOBOS 31 Dec 2026, again 1 Jan 2027)."""
import sys,subprocess,os
H=os.path.dirname(os.path.abspath(__file__));i,o,T=sys.argv[1],sys.argv[2],float(sys.argv[3]);X=.3;C=4.4
d=int((T-X+.1)*1000)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',i,'-i',H+'/endcard.mp4','-i',H+'/../../kora247-site/assets/sounds/outro-kora247.mp3','-filter_complex',
 f'[0:v]trim=0:{T},setpts=PTS-STARTPTS,settb=AVTB,fps=30,setsar=1,format=yuv420p[a];[1:v]settb=AVTB,fps=30,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=3,trim=0:{C},setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration={X}:offset={T-X}[v];'
 f'[0:a]aformat=channel_layouts=stereo:sample_rates=44100,atrim=0:{T},afade=t=out:st={T-.5}:d=0.5,apad=pad_dur=6[m];[2:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={d}|{d}[n];[m][n]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[s]',
 '-map','[v]','-map','[s]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-t',str(T-X+C),o],check=True)
