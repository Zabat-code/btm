from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json,shutil
r=Path('/home/gerardo/Desktop/btm/jh');out=r/'game/images/estados_iconos_20261012';doc=r/'docs/iconos_estados_20261012'
for f in ['AGENTS.md','game/73_rituales_elementales.rpy']:
 p=doc/'antes'/f;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(r/f,p)
# Motivos originales geométricos. Sin números, letras ni fuentes en los iconos.
names=['calor','quemadura','incendio','mojado','frio','congelado','mareo','desorientado','confusion','pesado','aturdido','paralisis','vulnerable','maldicion','eclipse','veneno','ceguera','fangoso','condena','sueno','sangrado','debilidad','prisa','escudo','coraza','regeneracion','fuerza','claridad','inmunidad','bendicion','santuario','contragolpe','vuelo','foco','silencio','cubrir','provocar','precision']
positive=set(names[22:34]+['cubrir','provocar','precision'])
for name in names:
 im=Image.new('RGBA',(64,64));d=ImageDraw.Draw(im);col='#f7ce76' if name in positive else '#ed9ba5';d.ellipse((2,2,61,61),fill='#151823ee',outline=col,width=3)
 def line(ps,c=col,w=4):d.line(ps,fill=c,width=w,joint='curve')
 def poly(ps,c=col):d.polygon(ps,fill=c)
 def circle(box,c=col,w=3):d.ellipse(box,outline=c,width=w)
 def arrow(x,y,up=True):
  line([(x,y+12),(x,y-10)]);poly([(x,y-15),(x-6,y-7),(x+6,y-7)] if up else [(x,y+17),(x-6,y+9),(x+6,y+9)])
 def shield(x=32,y=32,size=18):line([(x-size,y-size),(x+size,y-size),(x+size-3,y+8),(x,y+size),(x-size+3,y+8),(x-size,y-size)])
 def star(x,y,size=15):poly([(x,y-size),(x+4,y-4),(x+size,y),(x+4,y+4),(x,y+size),(x-4,y+4),(x-size,y),(x-4,y-4)])
 def drop(x=32,y=33,size=14):poly([(x,y-size-6),(x-size,y+5),(x-size+3,y+size),(x,y+size+3),(x+size-3,y+size),(x+size,y+5)],'#73d5ec')
 if name in ['quemadura','incendio']:
  poly([(17,47),(14,32),(25,35),(32,13),(36,30),(46,23),(50,41),(42,51),(24,51)],'#ff914c');poly([(27,48),(29,34),(36,29),(39,48)],'#ffeb9b')
  if name=='incendio':line([(12,20),(17,12)],'#ff914c',3);line([(47,14),(52,21)],'#ff914c',3)
 elif name=='calor':shield(size=13);line([(12,21),(17,15),(12,9)],'#ff914c',3);line([(48,43),(53,37),(48,31)],'#ff914c',3);arrow(32,35,False)
 elif name=='mojado':drop();circle((42,15,51,24),'#73d5ec',2)
 elif name in ['frio','congelado']:
  if name=='congelado':line([(14,17),(43,12),(51,42),(23,52),(14,17)],'#8eeaff',3)
  for angle in [0,math.pi/3,math.pi*2/3]:
   x,y=16*math.cos(angle),16*math.sin(angle);line([(32-x,32-y),(32+x,32+y)],'#8eeaff',3)
 elif name=='mareo':
  pts=[(32+(.9*i)*math.cos(i*.48),32+(.9*i)*math.sin(i*.48)) for i in range(22)];line(pts,'#d8b0ff',3)
 elif name=='desorientado':
  line([(14,19),(36,19),(36,36),(49,36)]);poly([(50,36),(42,29),(42,43)]);line([(15,47),(25,35),(20,29)],w=3)
 elif name=='confusion':line([(14,18),(46,46)]);line([(16,46),(47,18)]);circle((24,24,40,40),'#d8b0ff')
 elif name=='pesado':line([(27,17),(37,17),(42,45),(21,45),(27,17)],'#cdb08a');circle((27,10,37,20),'#cdb08a')
 elif name=='aturdido':star(32,30);line([(14,47),(23,51),(44,48)],w=2)
 elif name=='paralisis':poly([(35,11),(21,34),(32,34),(27,53),(46,27),(35,27)],'#ffe68a')
 elif name in ['escudo','vulnerable','inmunidad','cubrir']:
  shield(size=16)
  if name=='vulnerable':line([(33,15),(26,29),(37,34),(30,48)],'#151823',5)
  if name=='inmunidad':circle((23,24,41,41));line([(25,39),(39,26)],w=3)
  if name=='cubrir':circle((10,32,20,42));line([(15,42),(15,51),(22,51)],w=3)
 elif name=='maldicion':poly([(32,12),(18,32),(32,51),(46,32)],'#b49bda');line([(21,23),(43,43)],'#151823',4)
 elif name=='eclipse':d.ellipse((14,14,50,50),fill='#b49bda');d.ellipse((26,10,54,42),fill='#151823');star(16,45,5)
 elif name=='veneno':circle((19,21,45,43),'#a8d179');d.ellipse((25,28,29,32),fill='#a8d179');d.ellipse((35,28,39,32),fill='#a8d179');line([(25,43),(25,49),(39,49),(39,43)],'#a8d179');line([(15,17),(48,51)],'#a8d179',2)
 elif name in ['ceguera','claridad','precision']:
  line([(11,32),(23,22),(41,22),(53,32),(41,42),(23,42),(11,32)]);circle((26,26,38,38))
  if name=='ceguera':line([(15,49),(49,15)],w=5)
  if name=='claridad':star(47,15,7)
  if name=='precision':line([(32,10),(32,18)],w=2);line([(32,46),(32,54)],w=2);line([(7,32),(18,32)],w=2)
 elif name=='fangoso':poly([(13,43),(17,27),(27,39),(34,29),(47,37),(52,47),(13,47)],'#bfa17d');d.ellipse((21,18,28,25),fill='#bfa17d');d.ellipse((39,16,44,21),fill='#bfa17d')
 elif name=='condena':line([(18,15),(46,15),(18,49),(46,49),(18,15)],w=3);poly([(23,19),(41,19),(32,29)]);poly([(24,45),(40,45),(32,34)])
 elif name=='sueno':d.ellipse((16,13,48,48),fill='#b7b5ef');d.ellipse((29,10,52,37),fill='#151823');star(44,45,6)
 elif name=='sangrado':drop(size=13);d.polygon([(32,14),(18,38),(23,48),(39,48),(45,38)],fill='#ed7281');line([(13,19),(22,12)],'#ed7281',3)
 elif name in ['debilidad','fuerza']:line([(15,39),(22,27),(30,33),(39,22),(48,29),(48,44),(15,44)]);arrow(32,27,name=='fuerza')
 elif name=='prisa':line([(12,24),(25,32),(12,40)],w=5);line([(31,24),(44,32),(31,40)],w=5)
 elif name=='coraza':line([(21,13),(14,23),(20,30),(22,49),(42,49),(44,30),(50,23),(43,13),(36,20),(28,20),(21,13)]);line([(23,35),(41,35)],w=3)
 elif name=='regeneracion':poly([(16,42),(23,21),(42,19),(40,38),(16,42)],'#9ad9a1');line([(18,44),(40,23)],'#151823',3);star(45,44,7)
 elif name=='bendicion':star(32,35,13);d.ellipse((19,12,45,21),outline=col,width=3)
 elif name=='santuario':line([(14,48),(14,29),(32,12),(50,29),(50,48),(14,48)]);line([(25,48),(25,30),(39,30),(39,48)],w=3)
 elif name=='contragolpe':line([(13,22),(44,22),(48,34),(40,45),(23,45)]);poly([(19,45),(28,36),(28,53)]);line([(18,37),(39,14)],w=3)
 elif name=='vuelo':poly([(29,44),(13,34),(11,19),(31,31)]);poly([(35,44),(51,34),(53,19),(33,31)])
 elif name=='foco':circle((16,16,48,48));circle((24,24,40,40));d.ellipse((29,29,35,35),fill=col)
 elif name=='silencio':line([(16,38),(16,25),(24,25),(35,16),(35,47),(24,38),(16,38)]);line([(14,49),(50,13)],w=4)
 elif name=='provocar':poly([(15,14),(34,20),(49,14),(45,40),(32,49),(19,40)]);line([(22,29),(27,26)],'#151823',3);line([(36,26),(42,29)],'#151823',3);line([(26,38),(38,38)],'#151823',3)
 im.resize((96,96),Image.Resampling.LANCZOS).save(out/(name+'.png'))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
gallery=Image.new('RGB',(960,((len(names)+7)//8)*130),'#20232c');gd=ImageDraw.Draw(gallery)
for i,n in enumerate(names):
 x=(i%8)*120;y=(i//8)*130;im=Image.open(out/(n+'.png'));gallery.paste(im,(x+12,y+8),im);gd.text((x+5,y+107),n,font=font,fill='#ffffff')
gallery.save(doc/'CATALOGO.png');(out/'manifest.json').write_text(json.dumps({'estados':names,'estilo':'Motivos geométricos originales, 96px RGBA; contorno dorado beneficios/rosa perjuicios. Sin texto ni números.'},ensure_ascii=False,indent=2))
print(len(names),'iconos originales')
