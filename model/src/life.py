from placements import *
from people import student,cast
from residence import SHOP
import timing as tm
def flats():
 # Use one gait matched to the .413 m treads
 for t,x,i,mode in [(14,5.81,10,'upstairs'),(11,6.94,7,'upstairs'),(15,11.39,3,'downstairs'),(15,18.08,1,'upstairs')]:
  student(ZIWEI,(x,-25.296+(t+.5)*.413,.142+(t+1)*.1563),pi if mode=='upstairs' else 0,i,mode,'ziwei',32 if i!=1 else 34,turn=.101 if i==7 else -.053,first=-.103,final=1.096)
 for x,y,a,i,mode in [(3,-11.15,2.02,6,'talk'),(4.19,-10.8,-.96,14,'wait'),(13.5,-11.73,.38,3,'phone'),(1.49,-10.77,-1.89,12,'walk'),(24.1,-10.98,-1.538,7,'walk')]:
  student(ZIWEI,(x,y,4.529),a,i,mode,s=.93+.009*(i%9),phase=.29)
 student(ZIWEI,(-.81,-26.6,.155),1.566,2,'walk','ziwei',26,.953,-.072,.25,final=1.02)
 student(ZIWEI,(17.58,-28.56,.159),pi,14,'sit','ziwei',s=.96,turn=.12)
 student(ZIWEI,(-25.44,-28.51,.16),pi,5,'sit',s=.942)
 student(ZIWEI,(32.31,-25.75,.149),-pi/2,7,'walk','dorm')
 # Station staff, students working the terminals, one carrying a box.
 student(SHOP,(-6.104,-1.129,.224),-.03,2,'talk','parcel',s=.981,gear='none')
 student(SHOP,(-5.93,-3.206,.224),2.97,0,'wait','parcel',s=.988,turn=.108)
 student(SHOP,(-3.91,-2.84,.224),pi,8,'phone','parcel',s=.914,turn=.096)
 student(SHOP,(1.08,-2.926,.224),pi,10,'browse','parcel',s=.961)
 student(SHOP,(-1.89,.227,.226),2.37,5,'wait',s=.935)
 student(SHOP,(3.86,-1.23,.22),1.54,12,'browse','parcel',s=.99,turn=.13)
 student(SHOP,(6.64,-4.851,.152),-2.87,13,'phone','parcel',s=.932,turn=.017)
 student(SHOP,(7.38,-4.26,.222),-1.09,11,'talk','parcel',s=.976)
 student(SHOP,(-.52,-5.974,.146),1.366,4,'parcel','parcel',26,.943,-.163,.054,gear='backpack',first=-.033,final=1.065)
 student(SHOP,(-6.96,-7.142,.15),-1.597,9,'walk','parcel',24,1.012,.18,.072,first=-.08,final=1.07)
 student(SHOP,(-13.43,-2,.224),-pi,8,'wait')
 student(SHOP,(11.46,-8.2,.155),-1.52,6,'walk','parcel',28,.94,.053,.34,first=.382,final=1.095)
def playground():
 # runners in adjacent lanes, with a second group farther up the back straight
 for i,(lane,y,kit,period,step,s) in enumerate([(0,15.3,7,19,2.02,.967),(1,9.9,2,17,2.166,.951),(2,6.94,9,18,2.338,1.005),(3,4.2,10,19,2.14,.936),(5,24.23,12,20,2.08,.97),(6,-6.76,3,19,2.074,.987)]):
  student(TRACK,(-37.11-lane*1.22,y,.186 if lane%2==0 else .175),0,kit,'run','run',period,s,.045,.173*i,step=step,quality=16,first=-.64,final=2.26)
 for j in range(7):
  y=-24+j*7.36
  student(TRACK,(37.11+(j%3)*1.22,y,.18),pi,1+j*3,'run','pitch',21+j%3,.973,phase=.14*j,step=1.98,quality=7,first=-.71)
 # team bench
 for y in [-15.27,-13.97,-13.27,-10.58,10.57,11.92,14.59]:
  student(TRACK,(-49.42,y,.114),pi/2,int(abs(y)),'sit',s=.973,turn=R(-.57,.39),gear='none')
 for x,y,a,i,mode in [(-47.84,11.94,1.78,10,'talk'),(-47.45,13.29,1.47,2,'wait'),(-47.18,-15.3,1.23,12,'wait'),(-48.67,5.48,-1.11,12,'talk'),(-49.47,5.11,1.53,0,'wait'),(-48.37,-1.76,1.5,1,'phone')]:
  student(TRACK,(x,y,.131),a,i,mode,gear='none')
 for j,(x,y) in enumerate([(-19,-12),(-14,-22),(5.22,-34),(-6,-13),(21,4.56),(15.56,-15),(4,-2.3),(-25,8.7),(-1,2.71),(-11,16.43),(12,29),(-3,41.4),(-22,27),(8,34)]):
  c=3 if j%2 else 2
  angle=atan2(2-x,y+2)+R(-.6,.6)
  if j in (6,9,12,8):
   student(TRACK,(x,y,.237),angle,c,'run','pitch',21,.953,phase=.32*j,step=1.64,quality=6,first=-.83)
  else:student(TRACK,(x,y,.237),angle,c,'run',s=R(.91,1.032),phase=R(.1,.88))
 m=M(TRACK)
 for x in S:
  m.ball(0,25*x,.347,.116,'white',2)
  m.ball(-46.85,x*14.36,.283,.155,'terra',2)
 m.finish('练习球',13)
def arena():
 for x,y,a,i,mode in [(-6.76,-43.646,2.65,8,'phone'),(-4.44,-43.17,-1.11,10,'talk'),(6.56,-43.859,0,2,'wait'),(2.34,-43.561,pi,7,'walk')]:
  student(GYM,(x,y,1.889),a,i,mode,s=.947 if i==8 else .978)
 for x,y,a,i,mode in [(-12,-54.23,.57,3,'talk'),(-11.3,-55.25,-2.31,4,'wait'),(15.2,-53.55,.41,12,'sit'),(7.87,-56.75,-1.346,1,'phone'),(8.59,-55.88,-.35,8,'wait')]:
  student(GYM,(x,y,.155),a,i,mode,'arena',s=R(.94,.99),phase=R(0,1))
 student(GYM,(-.012,-53.47,.157),1.449,2,'walk','arena',25,.994,.11,.25)
 student(GYM,(-1.4,-54.33,.155),1.449,10,'walk','arena',24,.955,-.18,.37)
 student(GYM,(-6.422,-60.46,.149),-.423,9,'walk','arena',27,.99,-.117,.64,first=-.01)
 student(GYM,(14.47,-59.16,.156),1.612,6,'walk','arena',28,.936,-.301,.372,final=1.04)
 student(GYM,(-2.458,-41.86,1.892),-1.551,6,'walk',s=.936,phase=.102)
 for x,y,a,i in [(28,2.2,pi/2,0),(27.5,3.22,pi/2,1),(21,-1.17,-pi/2,5),(-21.48,1,pi/2,10)]:
  student(STARS,(x,y,.14 if x>0 else .105),a,i,'walk','stars',26,.959+.003*i,.086,.118*i)
def quarter():
 # crossing from the West Gate
 for s,x,y,i,p in [(1,-8.64,-6.24,9,26),(1,-9.51,-7.23,4,25),(-1,8.617,-7.56,1,27),(-1,7.85,-9.1,12,24)]:
  student(LIDE,(x,y,.124),pi if s==1 else 0,i,'walk','gate',p,s=.945+.0041*i,phase=i*.157)
 for x,y,a,i in [(-9.14,7.2,pi,0),(9.15,-.513,0,4),(13.86,15.047,0,10),(-4.43,11.68,pi,7),(-5.79,12.82,pi,6)]:
  student(LIDE,(x,y,.109),a,i,'walk','gate',25,s=.93+.006*i,turn=-.063,phase=i*.16)
 for x,y,a,i in [(13.26,-7.76,-1.2,5),(12.42,-7.833,1.33,6),(-8.41,-.09,pi,8)]:
  student(LIDE,(x,y,.13),a,i,'talk' if i!=8 else 'wait')
 for j in range(13):
  a=.693+2.398*j;r=18.14+2.14*(j%4)
  student(TIME,(r*cos(a),r*sin(a),.176),a+pi,5*j%16,'walk','time',24+j%4,s=R(.923,.986),phase=.161*j,quality=5)
 for j in range(3):
  a=-2.51+j*.074
  student(TIME,(18.367*cos(a),18.367*sin(a),.176),a+1.55,[2,0,5][j],'wait',s=R(.926,.97))
 # Fountain paths
 for x,y,a,i,mode in [(-7.92,6.83,1.6,2,'wait'),(-8.54,7.78,.235,12,'talk'),(-8.94,6.61,1.57,8,'wait'),(6.718,6.99,-1.52,1,'phone'),(8.96,3.05,-1.52,4,'wait'),(9.73,2.41,-2.17,0,'talk')]:
  student(FOUNTAIN,(x,y,.225),a,i,mode,'square',s=.924+.004*i,phase=.09*i)
 for x,y,a,i in [(-9,-7.072,-2.34,0),(-10.32,-6.622,-2.34,8),(1.2,11.296,pi/2,5),(3.7,12.31,pi/2,13),(-.69,24.56,pi,2),(.73,32.02,0,7),(-.07,46.2,pi,12),(22.74,22.56,-.77,0)]:
  student(FOUNTAIN,(x,y,.223 if y<14 else .195),a,i,'walk','square',25+i%4,s=.946+.003*i,phase=.11*i)
 # library
 for x,y,a,i in [(-14,-53.48,pi/2,10),(-13.61,-52.68,pi/2,1),(.74,-58.5,pi,6),(9,-51.4,-pi/2,3),(21.6,-54.54,pi,7),(20.4,-54.42,pi,8),(-.7,-66.3,0,4),(-1.63,-66.7,0,12),(25.48,-64.5,-1.43,14)]:
  student(NORTH,(x,y,.132),a,i,'walk','library',26+i%3,s=R(.925,1.),phase=i*.16,quality=6)
 for x,i in [(20.84,2),(-25.47,13),(-21.6,4)]:
  t=13+i%3
  student(NORTH,(x,-50.3+(t+.5)*.413,.142+(t+1)*.156),pi if i!=4 else 0,i,'upstairs' if i!=4 else 'downstairs','library',34,quality=9)
 for x,y,mode,i in [(-6.92,-55.58,'sit',7),(-2.9,-55.61,'sit',6),(2.89,-55.53,'sit',0),(12,-54.3,'phone',5),(-3.02,-37.4,'walk',4),(7.78,-35.79,'walk',10),(1.182,-37.1,'talk',1)]:
  student(NORTH,(x,y,.146 if y<-42 else 4.314),pi if mode=='sit' else -pi/2,i,mode,s=.993,phase=.168*i)
def south():
 # Pedestrians on the bridge
 p=W[776358616][1]
 L=LineString(p)
 for j in range(21):
  d=12+j*10.2;pt=L.interpolate(d);u,v=pt.coords[0];a,b=sub(L.interpolate(d+1).coords[0],(u,v))
  f=(u,v,8.393,atan2(a,-b))
  student(f,((.76 if j%2 else -1.13)+R(-.5,.57),0,0),pi if j%2 else 0,j%16,'walk','bridge',25+j%3,s=.948+.017*(j%4),phase=j*.31,quality=5)
 for j in range(6):
  i=R(.087,.95);p=LineString(W[1275154044][1]).offset_curve(1.)
  x,y=p.interpolate(i,normalized=True).coords[0]
  student(ORIGIN,(x,y,.45),1.945 if j%2 else -1.29,int(i*16),'walk' if j%2 else 'wait',s=.97,phase=i)
def build():
 flats();log('宿舍生活');playground();arena();log('运动区人物')
 quarter();south();log('学生',len(cast))
