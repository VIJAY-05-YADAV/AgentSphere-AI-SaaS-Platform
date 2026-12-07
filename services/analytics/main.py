from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from collections import Counter
import re
app=FastAPI(title='AgentSphere Analytics & Document Service',version='1.0.0')
class ChunkRequest(BaseModel): text:str=Field(min_length=1,max_length=2_000_000); chunk_size:int=Field(default=900,ge=100,le=4000); overlap:int=Field(default=120,ge=0,le=500)
@app.get('/health')
def health(): return {'status':'ok','service':'analytics-document-pipeline'}
@app.post('/documents/chunk')
def chunk(payload:ChunkRequest):
    words=payload.text.split(); chunks=[]; step=max(1,payload.chunk_size//6-payload.overlap//6)
    size=max(1,payload.chunk_size//6)
    for i in range(0,len(words),step):
        part=' '.join(words[i:i+size])
        if part: chunks.append({'index':len(chunks),'text':part,'word_count':len(part.split())})
    return {'chunks':chunks,'count':len(chunks),'word_count':len(words)}
@app.post('/documents/ingest')
async def ingest(file:UploadFile=File(...)):
    allowed={'.txt','.md','.csv','.json'}; suffix='.'+file.filename.split('.')[-1].lower() if '.' in file.filename else ''
    if suffix not in allowed: raise HTTPException(415,'Supported formats: TXT, MD, CSV, JSON')
    raw=await file.read()
    if len(raw)>10*1024*1024: raise HTTPException(413,'File exceeds 10 MB limit')
    try: content=raw.decode('utf-8')
    except UnicodeDecodeError: raise HTTPException(400,'File must be UTF-8 text')
    words=content.split(); return {'filename':file.filename,'status':'processed','characters':len(content),'words':len(words),'chunks':[{'index':i//150,'text':' '.join(words[i:i+150])} for i in range(0,len(words),150)]}
@app.post('/analytics/summary')
def summary(payload:dict):
    text=str(payload.get('text','')); words=re.findall(r"[A-Za-z0-9_'-]+",text.lower())
    return {'word_count':len(words),'character_count':len(text),'top_terms':Counter(words).most_common(8)}
