import math, urllib.request, os, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T="tiles"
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
z=14; x0,y0=t(27.005,75.745,z); x1,y1=t(26.68,75.905,z)
with ThreadPoolExecutor(8) as ex: list(ex.map(lambda p:get("s2cloudless-2023_3857",z,*p),[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]))
im=Image.new("RGB",((x1-x0+1)*256,(y1-y0+1)*256))
for x in range(x0,x1+1):
    for y in range(y0,y1+1):
        try: im.paste(Image.open(f"{T}/s2cloudless-2023_3857_{z}_{x}_{y}.jpg"),((x-x0)*256,(y-y0)*256))
        except Exception: pass
im.save("proj/assets/img/sat.jpg",quality=86)
json.dump({"z":z,"x0":x0,"y0":y0,"W":im.size[0],"H":im.size[1]},open("sat_meta.json","w")); print(im.size)
