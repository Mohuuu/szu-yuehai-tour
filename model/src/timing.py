fps=24
beat=15
bar=4*beat
edits=[
 ('opening',3,'荔园晴日'),
 ('gate',2,'立德门'),
 ('time',2,'时光广场'),
 ('square',2,'天人广场'),
 ('library',2,'汇典楼'),
 ('lake',2,'文山湖'),
 ('swans',3,'黑天鹅'),
 ('bridge',2,'召南天桥'),
 ('science',2,'科技楼'),
 ('dorm',2,'荔苑一号'),
 ('ziwei',2,'紫薇斋'),
 ('parcel',3,'菜鸟驿站'),
 ('stars',2,'仰望星空'),
 ('arena',2,'元平体育馆'),
 ('run',2,'田径运动场'),
 ('pitch',2,'绿茵场'),
 ('finale',3,'日光漫游')]
cuts={}
start=1
for i,(code,bars,name) in enumerate(edits):
 cuts[code]=(start,start+bars*bar-1)
 start+=bars*bar
last=start-1
def ft(code,f=.5):return int(round(cuts[code][0]*(1-f)+cuts[code][1]*f))
