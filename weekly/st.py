import sherpa_onnx,numpy as np,wave,sys
D='/home/claude/tts/st3/'
def mk():
    c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=2))
    return sherpa_onnx.OfflineTts(c)
def say(T,t,p,sid=6,speed=1.05,steps=12,lang='ar'):
    g=sherpa_onnx.GenerationConfig();g.sid=sid;g.num_steps=steps;g.speed=speed;g.extra['lang']=lang
    a=T.generate(t,g);x=np.array(a.samples,dtype=np.float32)
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(a.sample_rate);w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes());w.close();return len(x)/a.sample_rate
