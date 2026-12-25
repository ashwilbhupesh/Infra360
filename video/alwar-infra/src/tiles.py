import math, urllib.request, os, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T="tiles"; I="proj/assets/img"
def t(lat,lon,z):
    n=2**z; return int((lon+180)/360*n), int((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n)
def get(lay,z,x,y):
    f=f"{T}/{lay}_{z}_{x}_{y}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>800: return
    u=f"https://tiles.maps.eox.at/wmts/1.0.0/{lay}/default/g/{z}/{y}/{x}.jpg"
    for i in range(4):
        try: open(f,"wb").write(urllib.request.urlopen(u,timeout=30).read()); return
        except Exception as e: err=e
    print("fail",u,err)
def grid(lay,z,a,b,out):
    x0,y0=t(*a,z); x1,y1=t(*b,z)
    with ThreadPoolExecutor(8) as ex: list(ex.map(lambda p:get(lay,z,*p),[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]))
    im=Image.new("RGB",((x1-x0+1)*256,(y1-y0+1)*256))
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            try: im.paste(Image.open(f"{T}/{lay}_{z}_{x}_{y}.jpg"),((x-x0)*256,(y-y0)*256))
            except Exception: pass
    if im.width>8000: im=im.resize((im.width//2,im.height//2))
    im.save(out,quality=85); s=2**(13-z)*256
    return {"x":x0*s-5791*256,"y":y0*s-3466*256,"w":(x1-x0+1)*s,"h":(y1-y0+1)*s}
S2="s2cloudless-2023_3857"; TR="terrain-light_3857"; M={}
M["ncr"]=grid(S2,9,(29.0,75.6),(26.6,77.9),I+"/ncr9.jpg")
M["dist"]=grid(S2,11,(28.25,76.05),(26.95,77.25),I+"/dist11.jpg")
M["city"]=grid(S2,13,(27.72,76.47),(27.39,76.80),I+"/city13.jpg")
json.dump(M,open("tiles_meta.json","w"),indent=1); print(M)
