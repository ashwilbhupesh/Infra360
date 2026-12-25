import math, urllib.request, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter, ImageEnhance
T="tiles"; LAY="s2cloudless_3857"  # EOX Sentinel-2 cloudless 2016, CC BY 4.0
def t(lat,lon,z):
    n=2**z; return int((lon+180)/360*n), int((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n)
def get(z,x,y):
    f=f"{T}/{z}_{x}_{y}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>800: return
    u=f"https://tiles.maps.eox.at/wmts/1.0.0/{LAY}/default/g/{z}/{y}/{x}.jpg"
    for i in range(4):
        try: open(f,"wb").write(urllib.request.urlopen(u,timeout=30).read()); return
        except Exception as e: err=e
    print("fail",u,err)
z=15; x0,y0=t(26.84,75.50,z); x0-=0; W,Hh=5,8
ps=[(x,y) for x in range(x0,x0+W) for y in range(y0,y0+Hh)]
with ThreadPoolExecutor(8) as ex: list(ex.map(lambda p:get(z,*p),ps))
im=Image.new("RGB",(W*256,Hh*256))
for x,y in ps: im.paste(Image.open(f"{T}/{z}_{x}_{y}.jpg"),((x-x0)*256,(y-y0)*256))
im=im.resize((1080,int(1080*Hh/W)),Image.LANCZOS).crop((0,0,1080,1700))
im=ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.15)).enhance(.55)
im.save("proj/assets/img/farm.jpg",quality=86); print(im.size)
