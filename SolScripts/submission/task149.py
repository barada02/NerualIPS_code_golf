def p(p):
 n=range
 d=[[0]*3 for r in n(3)]
 for r in n(3):
  for a in n(3):
   t=0
   for c in n(3):
    for l in n(3):
     if p[r*4+c][a*4+l]==6:t+=1
   d[r][a]= 1 if t>=2 else 0
 return d
