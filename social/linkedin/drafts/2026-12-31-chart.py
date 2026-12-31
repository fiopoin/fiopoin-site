import json, math
from PIL import Image, ImageDraw, ImageFont
G='counties.json'  # plotly/datasets geojson-counties-fips.json (US Census boundaries)
F='/home/claude/fiopoin-site/tools/fonts/'
def f(w,s): return ImageFont.truetype(F+f'Inter-{w}.otf',s)
W,H=1080,1350; M=65
S=2  # supersample for smooth map
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
def wrap(text,font,width):
    out=[];line=''
    for w in text.split():
        t=(line+' '+w).strip()
        if d.textlength(t,font=font)<=width: line=t
        else: out.append(line); line=w
    out.append(line); return out
def para(x,y,text,font,fill,width,lh,dd=None):
    dd=dd or d
    for l in wrap(text,font,width):
        dd.text((x,y),l,font=font,fill=fill); y+=lh
    return y
d.text((M,56),'WHO OWNS THE PRESSURE UNDERGROUND',font=f('Bold',21),fill='#1F6FB2')
y=para(M,92,'Two answers in six weeks: a carbon storage permit and a $50 million jury verdict',f('Bold',34),'#1B2433',W-2*M,44)
y=para(M,y+6,'County lines from the U.S. Census Bureau. Highlights show where each event sits; disposal and storage sites are not drawn to scale.',f('Regular',17),'#5B6675',W-2*M,23)
# ---- map
lon0,lon1,lat0,lat1=-105.25,-101.35,30.85,32.95
mx0,my0=M,y+18; mw=W-2*M
k=math.cos(math.radians(32))
mh=int(mw*(lat1-lat0)/((lon1-lon0)*k))
def P(lon,lat): return ((mx0+(lon-lon0)/(lon1-lon0)*mw)*S, (my0+(lat1-lat)/(lat1-lat0)*mh)*S)
data=json.load(open(G))
feats=[ft for ft in data['features'] if ft['properties']['STATE'] in ('48','35')]
HL={('35','Eddy'):'#E9A23B',('48','Loving'):'#C9781E',('48','Reeves'):'#BFE3F5',('48','Culberson'):'#BFE3F5',('48','Upton'):'#8CC63F'}
big=Image.new('RGB',(mw*S,mh*S),'#EEF2F6')
bd=ImageDraw.Draw(big)
def rings(geom):
    if geom['type']=='Polygon': return [geom['coordinates'][0]]
    return [p[0] for p in geom['coordinates']]
for ft in feats:
    pr=ft['properties']; col=HL.get((pr['STATE'],pr['NAME']), '#F7F4EE' if pr['STATE']=='48' else '#F1EEE6')
    for r in rings(ft['geometry']):
        pts=[(x-mx0*S,y_-my0*S) for x,y_ in (P(*c) for c in r)]
        bd.polygon(pts,fill=col,outline='#C9CED6')
        if (pr['STATE'],pr['NAME']) in HL: bd.line(pts+[pts[0]],fill='#1B2433',width=3)
# state line: TX-NM border along 32N from -106.6 to -103.064, and -103.064 north
bd.line([(P(-106,32.0)[0]-mx0*S,P(-106,32.0)[1]-my0*S),(P(-103.064,32.0)[0]-mx0*S,P(-103.064,32.0)[1]-my0*S),(P(-103.064,33.2)[0]-mx0*S,P(-103.064,33.2)[1]-my0*S)],fill='#1B2A4A',width=6)
big=big.resize((mw,mh),Image.LANCZOS)
im.paste(big,(mx0,my0))
d.rectangle([mx0,my0,mx0+mw,my0+mh],outline='#D9DDE3',width=1)
def Q(lon,lat): return (mx0+(lon-lon0)/(lon1-lon0)*mw, my0+(lat1-lat)/(lat1-lat0)*mh)
# state labels
d.multiline_text(Q(-105.22,32.2),'NEW\nMEXICO',font=f('Bold',14),fill='#6B7480',spacing=4)
d.text(Q(-103.0,32.16),'TEXAS',font=f('Bold',14),fill='#6B7480')
# cities
def city(lon,lat,name,dx=8,dy=-10):
    x,y=Q(lon,lat); d.ellipse([x-4,y-4,x+4,y+4],fill='#1B2433'); d.text((x+dx,y+dy),name,font=f('Regular',15),fill='#1B2433')
city(-104.2288,32.4207,'Carlsbad')
city(-103.4932,31.4229,'Pecos',dx=-50,dy=-22)
city(-102.0779,31.9973,'Midland')
city(-101.8504,31.5835,'Midkiff',dx=-58,dy=6)
# callouts
def tag(x,y,title,lines,col,w=300):
    hh=38+22*len(lines)
    d.rectangle([x,y,x+w,y+hh],fill='white',outline=col,width=2)
    d.rectangle([x,y,x+6,y+hh],fill=col)
    d.text((x+16,y+8),title,font=f('Bold',17),fill='#1B2433')
    for i,l in enumerate(lines): d.text((x+16,y+32+22*i),l,font=f('Regular',15),fill='#3A4554')
    return hh
# Eddy / Loving verdict
ex,ey=Q(-103.9,32.55); lx,ly=Q(-103.58,31.83)
bx,by=Q(-102.95,32.90)
tag(bx,by,'$50 million verdict, Dec 22',['Disposal wells in Loving County, TX;','lease in Eddy County, NM. Jury in','Reeves County. Appeal planned.'],'#C9781E',320)
d.line([(bx,by+40),(lx+10,ly-4)],fill='#C9781E',width=2)
d.line([(bx,by+20),(ex+40,ey)],fill='#C9781E',width=2)
# SRA
sx,sy=Q(-105.2,31.42)
tag(sx,sy,'2022 seismic plan',['Northern Culberson and Reeves:','deep disposal cut 50%'],'#0091D2',270)
# Upton CO2
ux,uy=Q(-101.85,31.3)
ux2,uy2=Q(-102.66,31.22)
tag(ux2,uy2,'CO2 storage permit, Nov 13',['Milestone, Upton County: up to','1 million metric tons a year'],'#8CC63F',290)
# county name labels
for name,lon,lat in [('EDDY',-104.75,32.25),('LOVING',-103.6,31.84),('REEVES',-103.95,31.25),('CULBERSON',-104.85,31.75),('UPTON',-102.1,31.38)]:
    x,y=Q(lon,lat); fnt=f('Bold',14); d.text((x-d.textlength(name,font=fnt)/2,y-8),name,font=fnt,fill='#1B2433')
y=my0+mh+26
# ---- depth strip (horizontal)
d.text((M,y),'How deep each use goes (feet below surface)',font=f('Bold',19),fill='#1B2433'); y+=30
sx0,sx1=M+10,W-M-10
def X(ft): return sx0+(sx1-sx0)*ft/16000
rows=[('Shallow disposal: typically under 7,000 ft',0,7000,'#0091D2',True),
      ('Wolfcamp Shale and oil zones lie between',7000,11000,'#E9DFC9',False),
      ('Deep disposal: typically 11,000 to 16,000 ft',11000,16000,'#1B2A4A',False),
      ('CO2 storage (Upton County permit): 12,200 to 13,849 ft',12200,13849,'#8CC63F',False)]
for lab,a,b,c,fade in rows:
    if fade:
        for i in range(int(X(a)),int(X(b))):
            t=(i-X(a))/(X(b)-X(a)); d.line([(i,y),(i,y+20)],fill=(int(255-255*t),int(255-(255-0x91)*t),int(255-(255-0xD2)*t)))
    else: d.rectangle([X(a),y,X(b),y+20],fill=c)
    fl=f('Regular',15); tw=d.textlength(lab,font=fl)
    tx = X(b)+10 if X(b)+10+tw<=sx1 else X(a)-10-tw
    d.text((tx,y),lab,font=fl,fill='#3A4554')
    y+=36
for ft in (0,4000,8000,12000,16000):
    lab=f'{ft:,}'; d.text((X(ft)-d.textlength(lab,font=f('Regular',13))/2,y-4),lab,font=f('Regular',13),fill='#8A93A0')
y+=24
y=para(M,y,'Basin-wide capacity is not the gap. Local pressure is: 722 million gallons a day went to Permian disposal in 2025.',f('SemiBold',21),'#1B2433',W-2*M,28)
para(M,y+8,'Sources: Railroad Commission of Texas (permit 57099 fact sheet; Northern Culberson-Reeves plan, Mar 7, 2022); Milestone Environmental (Nov 13, 2026); Bloomberg via Claims Journal and The New Mexico News (Dec 28 and 29, 2026); TXPWC 2026 Report; U.S. Census county boundaries. Not legal or investment advice.',f('Regular',14),'#6B7480',W-2*M,19)
d.line([(M,1235),(W-M,1235)],fill='#D9DDE3',width=2)
ft=f('SemiBold',18); s='fiopoin.com  ·  carbonenergynexus.com  ·  uticamidstream.com  ·  watercapitalwire.com'
d.text(((W-d.textlength(s,font=ft))/2,1272),s,font=ft,fill='#1B2433')
im.save('/home/claude/fiopoin-site/social/linkedin/2026-12-31.png'); print('map',my0,mh,'end y',y)
