import json, zipfile, pathlib, hashlib
d=pathlib.Path('dist/downloads')
full=zipfile.ZipFile(d/'Patient_Journey_HVP.h5p')
small=zipfile.ZipFile(d/'Patient_Journey_Moodle.h5p')
def key(x):
    return '{machineName}-{majorVersion}.{minorVersion}'.format(**x)
libs={k.split('/')[0]:json.loads(full.read(k)) for k in full.namelist() if k.count('/')==1 and k.endswith('/library.json')}
import urllib.request,io
sources={k:full for k in libs}
for item in ['InteractiveVideo','CoursePresentation']:
    try:
        data=urllib.request.urlopen('https://api.h5p.org/v1/content-types/H5P.'+item,timeout=30).read()
        hub=zipfile.ZipFile(io.BytesIO(data))
        new={k.split('/')[0]:json.loads(hub.read(k)) for k in hub.namelist() if k.count('/')==1 and k.endswith('/library.json')}
        print('Hub',item,len(data),sorted(new))
        for k,v in new.items():
            if k not in libs:
                libs[k]=v
                sources[k]=hub
    except Exception as e: print('Hub',str(e))
keep=set()
def visit(obj):
    for group in ['preloadedDependencies','editorDependencies','dynamicDependencies']:
        for child in obj.get(group,[]):
            name=key(child)
            if name not in keep:
                keep.add(name)
                if name not in libs: print('Missing',name,'from',obj.get('machineName'))
                else: visit(libs[name])
visit(json.loads(small.read('h5p.json')))
print('Retain',sorted(keep),'Omit',sorted(set(libs)-keep))
for name,obj in libs.items():
    if 'H5P.InteractiveVideo' in str(obj):print('references IV',name)
out=d/'Willow_HVP.h5p'
with zipfile.ZipFile(out,'w') as z:
    for item in small.infolist():z.writestr(item,small.read(item))
    for k in sorted(keep):
        if k not in sources: continue
        package=sources[k]
        for item in package.infolist():
            if item.filename.startswith(k+'/') and not item.is_dir():
                z.writestr(item,package.read(item))
print('Package digest',hashlib.sha256(out.read_bytes()).hexdigest(),out.stat().st_size)
