"""Replace lines with later re-recordings. python3 voice_fix.py voicedir fixes.json   (fixes: [{slide,file,spans:[[from,to],..],text}]); run after voice.py, before make_week.py"""
import json,subprocess,shutil,os,sys
D=sys.argv[1];L=json.load(open(D+'/lines.json'))
for f in json.load(open(sys.argv[2])):
    v=next(x for x in L if x['slide']==f['slide']);t='cache/voy-fix';os.makedirs(t,exist_ok=True);v['text']=f.get('text',v['text'])
    open('/tmp/vf.py','w').write('V='+repr([('fix',[v['text']])]));json.dump({'1':[f['spans']]},open(t+'/map.json','w'))
    subprocess.run(['python3','voice.py','/tmp/vf.py',t,f['file']],check=True);n=json.load(open(t+'/lines.json'))[0];shutil.copy(n['wav'],v['wav']);v['dur']=n['dur'];print(v['slide'],round(v['dur'],1),v['text'])
json.dump(L,open(D+'/lines.json','w'),ensure_ascii=False,indent=0)
