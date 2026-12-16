import xml.etree.ElementTree as ET, math
import numpy as np
from shapely.geometry import Point, Polygon,LineString
import shapely
import json,os
def makedata(xml='refs/op.xml'):
 root=ET.parse(xml).getroot()
 def tags(x):return {z.get('k'):z.get('v') for z in x.findall('tag')}
 def xy(x):return [round((float(x.get('lon'))-113.934)*102885,3),round((float(x.get('lat'))-22.533)*110745,3)]
 nodes={n.get('id'):xy(n) for n in root.findall('node')}
 ways={int(w.get('id')):(tags(w),[nodes[n.get('ref')] for n in w.findall('nd')]) for w in root.findall('way')}
 pts={int(n.get('id')):(tags(n),nodes[n.get('id')]) for n in root.findall('node') if tags(n)}
 return ways,pts
W,N=makedata()
if __name__=='__main__':
 for i,(d,c) in W.items():
  a=np.array(c);x,y=np.mean(a,axis=0);w,h=np.ptp(a,axis=0)
  if 'name' in d and d.get('building') or d.get('amenity')=='university' or d.get('natural')=='water' or 'sport' in d or '广场' in d.get('name','') or d.get('leisure')=='stadium':
   print(i,d.get('name','?'),d.get('building',d.get('leisure','')),d.get('sport',''),d.get('building:levels','-'),'%d,%d  %dx%d'%(x,y,w,h))
 for i,(d,(x,y)) in N.items():
  if any(n in d.get('name','') for n in ('斋','场','馆','门','深大','驿站')):print('pt',i,d['name'],'%d %d'%(x,y))
sec,ns=makedata('refs/side.xml')
W={**sec,**W}
N={**ns,**N}
CAMP=Polygon(W[97548953][1])
SOUTH=Polygon(W[1037951940][1])
