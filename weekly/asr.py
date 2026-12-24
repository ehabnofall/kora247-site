"""python3 asr.py lines.json : what is really said in each cut line (Whisper medium, offline)"""
import sherpa_onnx,wave,numpy as np,json,sys,glob
D=glob.glob('/home/claude/asr/sherpa-onnx-whisper-*/')[0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=glob.glob(D+'*encoder.int8.onnx')[0],decoder=glob.glob(D+'*decoder.int8.onnx')[0],tokens=glob.glob(D+'*tokens.txt')[0],language='ar',task='transcribe',num_threads=2)
def hear(p):
    w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768;s=R.create_stream();s.accept_waveform(w.getframerate(),a);R.decode_stream(s);return s.result.text.strip()
if __name__=='__main__':
    for v in json.load(open(sys.argv[1])):print(f"{v['part']}/{v['slide']} {v['dur']:.1f}s\n  نص : {v['text']}\n  سمع: {hear(v['wav'])}",flush=True)
