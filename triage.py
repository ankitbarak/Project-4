import json,sys,urllib.request
text=open(sys.argv[1],encoding="utf-8").read()
prompt="Return JSON: category, urgency low/medium/high, reproducible true/false/unknown, missing_information array, rationale. Do not invent facts.\n\n"+text
data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False,"format":"json"}).encode()
r=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(r,timeout=120) as x:print(json.dumps(json.loads(json.loads(x.read())["response"]),indent=2))