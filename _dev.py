import base64, json, sys
n = sys.argv[1]
b = base64.b64encode(open(f'hall-{n}.jpg','rb').read()).decode()
zones = open('zones.json').read() if len(sys.argv) > 2 else 'null'
open('_dev.html','w').write(f'''<!DOCTYPE html><html><body style="margin:0;background:#000"><canvas id=c width=1600 height=1200 style="width:100vw"></canvas><script>
const Z={zones},N={n};const im=new Image();window.V=[0,0,1600];im.onload=window.R=()=>{{const g=c.getContext('2d');const [vx,vy,vw]=V,k=1600/vw;g.setTransform(1,0,0,1,0,0);g.fillRect(0,0,1600,1200);g.setTransform(k,0,0,k,-vx*k,-vy*k);g.drawImage(im,0,0);g.lineWidth=1/k;
g.fillStyle='#0ff';g.font=`bold ${{16/k}}px sans-serif`;
const st=vw<800?25:50;for(let x=0;x<=1600;x+=st){{g.strokeStyle=x%100?'rgba(0,255,255,.35)':'rgba(0,255,255,.9)';g.beginPath();g.moveTo(x,0);g.lineTo(x,1200);g.stroke();if(x%100==0)for(let y=vy+20/k;y<vy+vw*.75;y+=vw/6)g.fillText(x,x+2/k,y);}}
for(let y=0;y<=1200;y+=st){{g.strokeStyle=y%100?'rgba(0,255,255,.35)':'rgba(0,255,255,.9)';g.beginPath();g.moveTo(0,y);g.lineTo(1600,y);g.stroke();if(y%100==0)for(let x=vx;x<vx+vw;x+=vw/4)g.fillText(y,x+2/k,y-2/k);}}
if(Z){{const draw=(s,col)=>{{g.strokeStyle=col;g.lineWidth=3/k;g.beginPath();if(s.e){{const[cx,cy,rx,ry]=s.e;g.ellipse(cx,cy,rx,ry,0,0,7)}}else s.p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.stroke();}};
draw({{p:Z.outline}},'#f0f');Z.seats.forEach(s=>draw({{p:s}},'#ff0'));(Z.objects[N]||[]).forEach(s=>draw(s,'#0f0'));}}}};
im.src='data:image/jpeg;base64,{b}';</script></body></html>''')
