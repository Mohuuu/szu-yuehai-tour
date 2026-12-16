from kit import *
# Irregular sprays at the outer contour of a crown. Each leaf has its own pitched plane.
rr=random.Random(198303)
def spray(m,x,y,z,r,h,colors,ix,lv,a,e,flower):
 U=rr.uniform;choose=rr.choice
 sprays=(11,22,29)[lv]
 for k in range(sprays):
  t=a+k*2.3999632+U(-.24,.24)
  vz=cl((k/sprays-.39)*1.77+e*.15,-.97,.99)
  q=sqrt(1-vz*vz)
  dx,dy=cos(t)*q,sin(t)*q
  f=U(.77,1.15)
  ax=x+dx*r*f;ay=y+dy*r*f;az=z+vz*h*f
  angle=t+U(-1.1,1.1)
  if lv:
   n=6 if lv==1 else 9
   l=U(.107,.251)*r
  else:
   n=4
   l=U(.167,.35)*r
  base=cl(ix+choose([-1,0,0,1])+int(vz>.36),2 if flower else 0,5)
  for j in range(n):
   b=angle+j*2.4
   ca,sa=cos(b),sin(b)
   length=U(.7,1.54)*l
   w=U(.36,.65)*length
   pitch=U(-1.11,.97)+vz*.64
   dd=U(-.32,.32)*length
   psi=j/n-.4
   x1=ax+psi*dx*l*.66;y1=ay+psi*dy*l*.66;z1=az+psi*vz*l*.74
   x2=x1+length*ca;y2=y1+length*sa;z2=z1+pitch*length
   xc=x1+length*ca*.51;yc=y1+length*sa*.51;zc=z1+length*(pitch*.51+.25)
   ci=cl(base+choose([-1,0,0,0,1]),2 if flower else 0,5)
   m.face([(x1,y1,z1),(xc+sa*w,yc-ca*w,zc+dd),(x2,y2,z2),(xc-sa*w,yc+ca*w,zc-dd)],colors[ci])
