from make import *
def addCampus():
 runcampus()
 import athletics
 athletics.build()
def views():
 return [(TRACK,(181,-105,122),(0,0,4),36),(TRACK,(-33,-48,2.17),(-57,6,5.5),31),(TRACK,(16,191,96),(0,3,3),32),(TRACK,(10,-75,8.2),(-33,-2,4.2),32)]
def sports():
 addCampus()
 import gym
 gym.build()
def gymviews():
 return [(GYM,(4,-102,9),(0,-38,7),34),(GYM,(-12,-78,3),(0,-43.7,7.6),29),(GYM,(14,-68,2.35),(6,-42,6.5),28),(STARS,(51,16,18),(-6,-3,5),35),(TRACK,(225,-56,157),(-46,6,4),34)]
def living():
 sports()
 import station
 station.build()
def lv():
 return [(ZIWEI,(65,-157,75),(2,-4,20),39),(ZIWEI,(19,-42,4.3),(3.1,-9.0,12),26),(ZIWEI,(3,-32.39,1.96),(6,-13,5.6),30),(ZIWEI,(-83,-132,84),(2,-5,25),35),(ZIWEI,(7,137,67),(0,3,22),32)]
def cnviews():
 from residence import SHOP
 return [(SHOP,(-6,-16,2.45),(.7,-2.,1.873),29),(SHOP,(-2,-10,1.82),(1,-2,2.1),28),(SHOP,(8,-12,1.82),(.7,-2.,1.839),30),(ZIWEI,(4,-36,2),(8,-10,6.7),29),(ZIWEI,(26,-62,21),(-10,-10,11),32)]
def grounds():
 living()
 import welcome
 welcome.build()
def gtviews():
 return [(LIDE,(7,-36,6.85),(1,4.3,5.46),26),(LIDE,(-6,3,2.11),(0,21,2.37),32),(LIDE,(-9,-36,22),(1,38.,2.65),33),(LIDE,(-5,52,43),(0,125,3),32),(TIME,(-29,-26,19),(0,0,1),32)]
def schools():
 grounds()
 import academic as ac
 ac.libnorth();ac.fountain()
def acviews():
 return [(FOUNTAIN,(21,-48,32),(-12,17,3.22),31),(FOUNTAIN,(-21,-19,5),(5,11,2.5),40),(FOUNTAIN,(13,-17,7.5),(-3,12,2.4),30),(NORTH,(12,-94,9),(0,-33,9),31),(NORTH,(51,-111,65),(-6,-26,7),31),(FOUNTAIN,(9,-58,68),(-4,43,1),33)]
def deep():
 schools()
 import science
 science.build()
def sciviews():
 return [(TECH,(137,-107,82),(0,0,44),49),(TECH,(-112,-154,92),(0,0,35),44),(TECH,(141,97,64),(0,0,50),45),(ORIGIN,(-311,108,268),(-16,-85,7),27),(ORIGIN,(209,11,110),(-55,-41,10),29)]
def waters():
 deep()
 import lakeside,wildlife
 lakeside.build();wildlife.flock()
def laketests():
 from wildlife import FAMILY
 return [(LAKE,(-132,-224,161),(27,20,0),34),(LAKE,(79,-134,126),(-26,-6,0),34),(LAKE,(-88,-38,63),(17,4,0),27),(LAKE,(-10,29,17),(12,-34,2),38),(FAMILY,(-1,-6,.832),(.17,0,.62),41),(FAMILY,(3,-4.9,1.7),(.05,0,.46),36)]
def lived():
 waters()
 import life
 life.build()
