"""One hand-made video (ad) to the Kora247 YouTube channel: as a Short and as a normal 16:9 video (post_reel.yml, youtube=yes).
Covers beside it, if any: <name>-cover.jpg (tall, opens the Short for half a second) and <name>-cover-wide.jpg (1280x720).
Usage: python3 yt_ad.py <file.mp4>   (title and caption from <file.mp4>.json)"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import yt_upload
f = sys.argv[1]; m = json.load(open(f + '.json', encoding='utf-8'))
tall, wide = f[:-4] + '-cover.jpg', f[:-4] + '-cover-wide.jpg'
if m.get('ai'): os.environ['YT_AI'] = '1'  # AI-made picture: YouTube wants it declared
title, desc = m['title'][:85], m['caption']; tags = ["Kora247", "الكرة المصرية", "الأهلي", "الزمالك", "الدوري المصري"]
bad = 0


def thumb(vid, jpg):
    if os.path.exists(jpg):
        try: yt_upload.set_thumbnail(vid, jpg)
        except Exception as e: print('thumbnail failed', jpg, e)


try:
    short = f
    if os.path.exists(tall):
        short = 'short.mp4'; subprocess.run(['bash', os.path.join(H, 'tiktok_copy.sh'), f, tall, short], check=True)
    vid = yt_upload.upload(short, title + ' #Shorts', desc + ' #Shorts', tags + ['Shorts']); print('SHORT', vid); thumb(vid, tall)
except Exception as e: print('SHORT FAILED', e, getattr(e, 'read', lambda: b'')()[:300]); bad = 1
try:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f, '-filter_complex',
                    '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:6,eq=brightness=-0.12[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]',
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', 'wide.mp4'], check=True)
    vid = yt_upload.upload('wide.mp4', title, desc, tags); print('VIDEO', vid); thumb(vid, wide)
except Exception as e: print('VIDEO FAILED', e, getattr(e, 'read', lambda: b'')()[:300]); bad = 1
sys.exit(bad)
