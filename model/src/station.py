from residence import *
KRAFT=['D49D60','CE9354','DEAD77','C68B51','D9A66C','DFB682','B7824F','D5A273']
def parcel(m,x,y,z,w,d,h,a=0,detail=True,bag=False):
 with m.at(x,y,z,a):
  tape=pick(['ECB05D','DEB786','F3D3A2','C78436','EBC473','D7A266'])
  if bag:
   color=pick(['ivory','aqua','gray','steel','ivory','slate'])
   m.ball(0,0,h*.39,(w*.5,d*.5,h*.5),color,2,True,.183)
   m.box(0,-d*.072,h*.798,.21*w,.42*d,.012,'paper')
   return
  m.box(0,0,h/2,w,d,h,pick(KRAFT))
  m.box(0,0,h+.003,.162*w,d+.01,.008,tape)
  m.box(0,-d*.5-.002,h*.855,w*.153,.008,h*.299,tape)
  m.box(-.145*w,-d*.5-.004,h*.532,.326*w,.009,h*.382,'paper')
  if detail:
   m.box(.219*w,0,h+.006,w*.276,d*.493,.008,'white')
   for q in row(6,.035*w,.219*w):m.box(q,0,h+.011,w*R(.006,.023),d*.194,.007,'ink')
   for q in row(3,.061*h,h*.591):m.box(-.156*w,-d*.5-.011,q,.216*w,.004,.012*h,'ink')
   for q in row(5,.032*w,-.15*w):m.box(q,-d*.5-.011,h*.444,w*R(.007,.021),.005,h*.098,'slate')
   m.box(.336*w,-d*.5-.011,h*.358,.124*w,.006,.144*h,pick(['terra','blue','orange','slate']))
def shelf(b,x,y,z,n,width=.69,length=2.59,height=2.23,tag=True):
 with b.at(x,y,z):
  # steel uprights and tiers
  for sd in S:
   for j in S:b.box(sd*width*.46,j*length*.47,height*.5,.052,.051,height,'rail')
  for j in range(6):
   zz=.082+j*.402;b.box(0,0,zz,width,length,.054,'steel')
   b.box(0,-length*.497,zz,width+.02,.032,.057,'cainiao')
   u=-length/2+.031
   while u<length/2-.223:
    W=min(R(.18,.57),length/2-u-.013);H=R(.134,.334);D=R(.342,width-.023)
    if W>.10:parcel(b,R(-.041,.041),u+W/2,zz+.029,D,W,H,R(-.053,.053),False,rand()<.24)
    u+=W+.04
   if j<5:
    for side in S:b.box(side*width/2,.0,zz+.05,.028,length,.057,'slate')
  if not tag:return
  s1=pick(['1C829F','23518F','267EAD']);s2=pick(['13947E','008778','25818C'])
  b.box(0,-length*.5-.043,1.082,width+.019,.084,2.18,s1)
  b.box(0,-length*.5-.094,1.94,width*.91,.033,.376,'white')
  b.box(0,-length*.5-.12,2.071,width*.91,.031,.095,s2)
  b.text('货架号',0,-length*.5-.145,2.081,.056,'white','cn',.06,.009)
  b.text('%02d - %02d'%(n,n+1),0,-length*.5-.135,1.875,.105,'ink','num',.04,.012)
  for i,txt in enumerate(['取件范围','自助取件']):
   b.box(0,-length*.5-.112,1.6-i*.31,width*.91,.03,.236,'foam')
   b.box(0,-length*.5-.131,1.68-i*.31,width*.91,.021,.094,s2)
   b.text(txt,0,-length*.5-.152,1.682-i*.31,.061,'white','cn',.01,.01)
   for v in range(2):b.box(0,-length*.5-.139,1.57-.041*v-i*.31,width*.525,.026,.016,'gray')
  b.box(0,-length*.5-.112,.665,width*.816,.024,.646,'EBF7FA')
  b.box(0,-length*.5-.131,.689,width*.747,.022,.123,'cainiao')
  b.text('菜鸟驿站',0,-length*.5-.151,.693,.081,'white','cn',.10,.01)
  b.box(0,-length*.5-.127,.504,width*.395,.03,.029,s2)
def trolley(b,x,y,a=0):
 with b.at(x,y,.158,a):
  b.box(0,0,.203,1.24,.687,.103,'cainiao')
  for k in S:
   for j in S:b.rod((.46*k,j*.267-.046,.089),(.46*k,j*.267+.046,.089),.095,'tire',14)
   b.cyl(-.554,.26*k,.617,.028,.89,'silver',8)
  b.rod((-.56,-.264,1.07),(-.56,.264,1.07),.046,'dark')
  for xx in [-.231,.307]:
   for i in range(2):parcel(b,xx,.0,.264+i*.34,.51,.59,.329,R(-.06,.06))
  parcel(b,-.114,0,.944,.511,.48,.287,.12)
def station():
 # working local X across facade; front apron projects towards the road
 b=M(SHOP)
 b.box(0,-.475,.158,18.397,7.634,.117,'DCD7CE')
 b.box(0,.043,4.102,18.69,6.414,.18,'foam')
 b.box(0,3.38,2.057,18.343,.143,3.9,'ivory')
 for s in S:b.box(s*9.08,.53,2.2,.238,5.77,4.106,'cream')
 for x in row(15,1.21):b.box(x,-.48,.22,.016,7.473,.009,'B0ACA4')
 for y in row(6,1.17,-.48):b.box(0,y,.221,18.21,.021,.009,'B2B2A6')
 glasswall(b,-6.924,.508,.223,3.98,3.483,3,'glass3','dark',.084,[.0,.823,1])
 glasswall(b,5.86,.563,.217,6.41,3.46,5,'glass3','slate',.106,[0,.81,1])
 for xx in [-4.92,-1.71,1.1,2.59]:b.box(xx,.484,1.97,.124,.182,3.53,'ink')
 b.box(-1.25,.517,3.275,7.41,.169,.961,'glass')
 for yy in [-1.73,.047,1.826]:
  for xx in row(5,3.63):
   b.box(xx,yy,3.875,2.11,.18,.16,'steel')
   b.box(xx,yy,3.768,2.013,.129,.067,'light')
 for x in row(8,2.08):b.box(x,-.634,3.979,.098,5.146,.105,'ivory')
 # entrance pelmet with parcel / bird mark
 b.box(0,-2.853,3.583,18.704,.69,1.12,'cainiao')
 b.box(0,-3.2,4.075,18.66,.084,.148,'1999F1')
 b.box(0,-3.204,3.069,18.708,.071,.076,'foam')
 b.box(0,-2.411,4.18,18.99,1.94,.191,'white')
 for u in [-8.94,-4.614,1.91,8.95]:b.box(u,-2.788,1.696,.211,.328,3.051,'foam')
 b.text('菜鸟驿站',-1.04,-3.288,3.599,.737,'white','cn',.097,.067)
 with b.at(-3.283,-3.291,3.553):
  b.polyXZ([(-.399,.091),(-.281,.31),(.266,.284),(.048,.062),(.024,-.047),(.199,-.047),(.52,.269),(.32,-.286),(-.131,-.317),(-.317,-.15),(-.216,.052)],0,.068,'paper')
  b.polyXZ([(.14,.281),(.421,.27),(.262,.09),(.006,.10)],-.021,.016,'orange')
  b.rod((-.106,-.023,.183),(-.106,-.006,.183),.043,'cainiao',14)
 b.box(1.068,-3.261,3.59,.024,.046,.593,'white')
 b.text('深圳大学紫薇斋站',3.32,-3.286,3.704,.343,'white','cn',.106,.062)
 b.text('CAINIAO   STATION',3.28,-3.274,3.349,.146,'paper','en',.24,.061)
 b.text('自助取件',7.672,-3.26,3.565,.279,'paper','cn',.104,.053)
 b.text('寄件服务',-7.421,-3.26,3.565,.279,'paper','cn',.104,.053)
 for j,k in enumerate(row(4,1.52,5.34)):shelf(b,k,-1.28,.231,25+2*j)
 for j,k in enumerate(row(8,1.48,-1.04)):shelf(b,k,2.299,.222,7+2*j,length=1.86,tag=(1<j<7))
 for j,u in enumerate([-3.73,-1.064,.812]):
  b.box(u,.022,2.796,.673,.116,.416,'teal')
  for side in S:b.cyl(u+side*.27,.022,3.395,.012,.841,'steel',5)
  b.text(str(11+2*j),u,-.062,2.79,.25,'white','num',.077,.035)
 # parcel return counter and scanner
 b.box(-6.725,-2.081,.771,3.411,.94,1.095,'D3B687')
 b.box(-6.725,-2.09,1.349,3.55,1.058,.106,'wood')
 b.box(-6.725,-2.581,.794,3.295,.05,.612,'ivory')
 b.text('寄件处',-6.732,-2.624,.781,.323,'cainiao','cn',.134,.036)
 for j in range(3):parcel(b,-7.943+j*.623,-2.152,1.408,.53,.423,.338,R(-.078,.079))
 b.box(-5.652,-2.266,1.446,.42,.234,.057,'slate')
 b.box(-5.644,-2.212,1.642,.078,.07,.408,'rail')
 b.box(-5.644,-2.22,1.765,.546,.087,.359,'ink')
 b.box(-5.644,-2.267,1.765,.502,.036,.314,'glass2')
 for xx in [-3.692,1.15]:
  b.box(xx,-1.922,.805,.554,.637,1.164,'white')
  b.box(xx,-1.91,1.401,.614,.728,.108,'cainiao')
  b.box(xx,-1.664,1.71,.575,.174,.478,'slate')
  b.box(xx,-1.756,1.71,.486,.031,.381,'aqua')
  b.box(xx,-2.249,.811,.447,.033,.46,'cainiao')
  b.text('取件',xx,-2.277,.811,.144,'white','cn',.157,.029)
 # signage and parcel trolley, additional bench and recycling
 trolley(b,-5.348,-4.281,-.181)
 with b.at(-3.024,-3.28,.241,.1):
  b.box(0,0,.635,.788,.072,1.18,'white')
  b.box(0,-.047,.637,.699,.062,1.096,'blue')
  b.text('取件入口',0,-.099,.863,.15,'white','cn',.041,.021)
  for sd in S:
   b.rod((.34*sd,.0,1.25),(.34*sd,.39,.0),.04,'wood')
   b.rod((.34*sd,.0,1.25),(.34*sd,-.21,.0),.04,'wood')
   b.rod((.101,-.097,.647),(-.043,-.097,.647+.114*sd),.017,'white')
  b.box(-.033,-.087,.646,.264,.05,.035,'white')
 for xx in [-8.74,8.9]:
  planter(b,xx,-3.557,.22,1.24,1.207,.44,'stone',None)
  addplant(b,xx,-3.55,.538,1,'yucca')
 b.finish('菜鸟驿站 · 取件货架与寄件台',6)
 # parcel lockers with blue terminals
 b=M(SHOP)
 with b.at(-12.718,-.495,.167):
  b.box(0,0,1.23,6.52,.903,2.43,'blue')
  for j,x in enumerate(row(14,.456)):
   for k,z in enumerate(row(7,.33,1.217)):
    c=pick(['ivory','porcelain','trim','D7E6F2'])
    if j in (6,7) and 2<k<6:continue
    b.box(x,-.47,z,.431,.044,.298,c)
    b.box(x+.134,-.498,z,.038,.012,.04,'steel')
   b.box(x,-.57,2.349,.427,.06,.084,'aqua')
  b.box(0,-.506,1.55,.69,.11,.621,'ink')
  b.box(0,-.581,1.56,.616,.058,.525,'aqua')
  b.box(0,-.586,1.049,.448,.092,.09,'navy')
  b.box(0,0,2.608,6.786,2.07,.38,'cainiao')
  b.text('自助快递柜',0,-1.078,2.592,.236,'white','cn',.207,.06)
 for i in range(3):
  x=-19.42+i*1.45;b.box(x,-.782,.769,1.26,1.47,1.23,'teal')
  b.box(x,-.782,1.404,1.317,1.49,.112,'jade')
  b.text('纸箱回收',x,-1.563,.894,.206,'white','cn',.064,.049)
  for k in range(3):b.box(x,-.862,1.531+k*.11,1.106,.97,.115,pick(KRAFT),R(-.22,.22))
 b.finish('自提柜与纸箱回收',6)
def build():
 build_dorms();station();log('荔苑一号与驿站完成')
