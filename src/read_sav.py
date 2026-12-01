import struct,zipfile,glob,json
for name,pat in [('WVS','F00011409*'),('EVS','ZA7503_v3*')]:
 z=zipfile.ZipFile(glob.glob('./'+pat)[0]); f=z.open(z.namelist()[0]); h=f.read(176); layout,nslots,comp,w,n,bias=struct.unpack('<5id',h[64:92]); slots=[]; labels={}; long={}; pending={}
 def i(): return struct.unpack('<i',f.read(4))[0]
 while True:
  t=i()
  if t==2:
   typ,lab,miss,pr,wr=struct.unpack('<5i',f.read(20)); v=f.read(8).decode().strip(); l=''
   if lab:
    k=i(); l=f.read((k+3)//4*4)[:k].decode('utf8','replace')
   f.read(abs(miss)*8); slots.append((v,typ,l))
  elif t==3:
   pending={}
   for _ in range(i()):
    val=struct.unpack('<d',f.read(8))[0]; k=f.read(1)[0]; l=f.read((k+1+7)//8*8-1)[:k].decode('utf8','replace'); pending[val]=l
  elif t==4:
   for _ in range(i()): labels[slots[i()-1][0]]=pending
  elif t==6: f.read(i()*80)
  elif t==7:
   st,sz,c= i(),i(),i(); b=f.read(sz*c)
   if st==13: long=dict(x.split('=',1) for x in b.decode().split('\t') if '=' in x)
  elif t==999: i();break
  else: raise Exception(t)
 print(name,nslots,len(slots),n,flush=True)
 wanted=['S003','S020','S017','S002','S002VS','S002EVS','S024','S025','S021','X001','X002','X003','X007','X011','X025','X028','X049','X048','F050','F063','A006','F034','F025','F028','F024']
 idx={long.get(v,v).upper():j for j,(v,t,l) in enumerate(slots) if t==0}; sel=[v for v in wanted if v in idx]; print([(v,slots[idx[v]],labels.get(slots[idx[v]][0])) for v in sel],flush=True)
 with open('/tmp/'+name+'.bin','wb') as out:
  while b:=f.read(8*1024*1024):out.write(b)
 with open('/tmp/'+name+'.json','w') as out:json.dump(dict(n=n,nslots=nslots,idx={v:idx[v] for v in sel},labels={v:labels.get(slots[idx[v]][0],{}) for v in sel}),out)
