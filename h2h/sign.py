"""python3 sign.py IN OUT CUT [old]  -> IN up to CUT seconds, then OUR ending (new look since 1 Jan 2027, BOBOS: «خلي الاوتره تمشي معاه»: coloured bars wipe, logo slam, address and follow line, voice outro). "old" = the former quiet card. Every hand-made video goes through this, no exception (BOBOS 31 Dec 2026, 1 Jan 2027). The picture is drawn by outro_render.py."""
import sys,subprocess,os
H=os.path.dirname(os.path.abspath(__file__));i,o,T=sys.argv[1],sys.argv[2],float(sys.argv[3]);VO=H+'/../../kora247-site/assets/sounds/outro-kora247.mp3';F='fps=30,setsar=1,format=yuv420p'
E=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart']
if 'old' in sys.argv:
    X=.3;C=4.4;d=int((T-X+.1)*1000)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',i,'-i',H+'/endcard.mp4','-i',VO,'-filter_complex',
     f'[0:v]trim=0:{T},setpts=PTS-STARTPTS,settb=AVTB,{F}[a];[1:v]settb=AVTB,{F},tpad=stop_mode=clone:stop_duration=3,trim=0:{C},setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration={X}:offset={T-X}[v];'
     f'[0:a]aformat=channel_layouts=stereo:sample_rates=44100,atrim=0:{T},afade=t=out:st={T-.5}:d=0.5,apad=pad_dur=6[m];[2:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={d}|{d}[n];[m][n]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[s]',
     '-map','[v]','-map','[s]',*E,'-t',str(T-X+C),o],check=True)
else:
    T=round(T*30)/30;C=4.6;d=int((T+.22)*1000);h=int((T+.2)*1000)  # the bars cover the whole picture at T; the voice starts as the logo lands
    w=f"[3:v]fps=30,format=rgba,tpad=start_duration={T-.3}:start_mode=add:color=black@0[w]"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',i,'-i',H+'/outro2.mp4','-i',VO,'-framerate','30','-start_number','0','-i',H+'/wipe/%02d.png','-f','lavfi','-i',"aevalsrc='.55*sin(2*PI*(46*t+38*(1-exp(-t*22))/22))*exp(-t*9)':s=44100:d=0.6",'-filter_complex',
     f"[0:v]{F},tpad=stop_mode=clone:stop_duration=6,trim=0:{T+C},setpts=PTS-STARTPTS[a];[1:v]{F},setpts=PTS-STARTPTS+{T}/TB[b];[a][b]overlay=eof_action=repeat:enable='gte(t,{T-.001})'[j];{w};[j][w]overlay=eof_action=pass:enable='between(t,{T-.3},{T+.33})'[v];"
     f'[0:a]aformat=channel_layouts=stereo:sample_rates=44100,atrim=0:{T},afade=t=out:st={T-.25}:d=0.25,apad=whole_dur={T+C}[m];[2:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={d}|{d}[n];[4:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={h}|{h}[k];[m][n][k]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.9[s]',
     '-map','[v]','-map','[s]',*E,'-t',str(T+C),o],check=True)
n=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout)
if abs(n-(T+4))>1: sys.exit(f'the picture stops at {n:.1f} s, the ending is not whole')
