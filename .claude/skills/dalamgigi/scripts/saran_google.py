import json,urllib.request,urllib.parse,sys,time
def s(q,ds=''):
  u='https://suggestqueries.google.com/complete/search?client=firefox&hl=id&gl=id&q='+urllib.parse.quote(q)+('&ds='+ds if ds else '')
  try:return json.loads(urllib.request.urlopen(u,timeout=15).read().decode('utf-8','ignore'))[1]
  except Exception as e:return ['ERR '+str(e)]
out={}
for q in sys.argv[1:]:
  for ds in ('',):
    out[(ds or 'g')+':'+q]=s(q,ds);time.sleep(0.3)
for k,v in out.items():print(k,'|',' ; '.join(v))
