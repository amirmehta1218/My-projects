from math import *

# ACT MATH TOOLKIT for TI-84 Plus CE Python
# Any number prompt accepts math:
#  1+5/8   6.5*12   sqrt(2)   sin(50)
# Trig uses DEGREES. log()=log10, ln()

def sind(a):
  return sin(radians(a))
def cosd(a):
  return cos(radians(a))
def tand(a):
  return tan(radians(a))

E={"sin":sind,"cos":cosd,"tan":tand,
 "sqrt":sqrt,"log":log10,"ln":log,
 "pi":pi,"e":e,"abs":abs,
 "cbrt":lambda v:(v**(1/3) if v>=0 else -((-v)**(1/3)))}

def num(p):
  while True:
    try:
      return float(eval(input(p),E))
    except:
      print("bad input, retry")

def nums(p):
  v=eval(input(p),E)
  if type(v) in (int,float):
    return [float(v)]
  return [float(x) for x in v]

def fr(x):
  # show decimal and fraction if simple
  for d in range(1,1001):
    n=round(x*d)
    if abs(x*d-n)<1e-7:
      if d==1:
        return str(int(n))
      return str(int(n))+"/"+str(d)+" ("+str(round(x,5))+")"
  return str(round(x,6))

def comb(n,k):
  n=int(n);k=int(k)
  if k<0 or k>n:
    return 0
  r=1
  for i in range(k):
    r=r*(n-i)//(i+1)
  return r

def pause():
  input("[enter]")

# ---------- tools ----------

def fracpart():
  print("Fractions of a total + rest")
  f=nums("fractions (1/2,1/3): ")
  rest=num("count of the rest: ")
  left=1-sum(f)
  t=rest/left
  print("rest fraction="+fr(left))
  print("TOTAL="+fr(t))
  for x in f:
    print(" "+fr(x)+" -> "+fr(x*t))

def stats():
  L=sorted(nums("list (87,85,78): "))
  n=len(L)
  if n%2:
    md=L[n//2]
  else:
    md=(L[n//2-1]+L[n//2])/2
  print("sorted:",[fr(x) for x in L])
  print("n="+str(n)+" sum="+fr(sum(L)))
  print("MEAN="+fr(sum(L)/n))
  print("MEDIAN="+fr(md))
  c={}
  for x in L:
    c[x]=c.get(x,0)+1
  m=max(c.values())
  if m>1:
    print("MODE=",[fr(k) for k in c if c[k]==m])
  else:
    print("MODE=none")
  print("RANGE="+fr(L[-1]-L[0]))

def cuts():
  print("Pieces from board (same units!)")
  print("ft->in: type 6.5*12")
  L=num("board length: ")
  p=num("piece length: ")
  w=num("waste per cut: ")
  n=int(floor((L+w)/(p+w)+1e-9))
  print("PIECES="+str(n))
  print("uses "+fr(n*p+(n-1)*w)+" of "+fr(L))

def prob():
  a=num("P(A)= ")
  b=num("P(B)= ")
  print("Mutually exclusive:")
  print(" A or B="+fr(a+b)+"  A&B=0")
  print("Independent:")
  print(" A and B="+fr(a*b))
  print(" A or B="+fr(a+b-a*b))
  print("not A="+fr(1-a)+" not B="+fr(1-b))

def draw():
  print("Draw w/o replacement")
  N=num("total items: ")
  G=num("items of color: ")
  k=num("how many drawn: ")
  j=num("want exactly # of color: ")
  t=comb(N,k)
  p=comb(G,j)*comb(N-G,k-j)/t
  print("P="+fr(p))
  print("=C("+str(int(G))+","+str(int(j))+")*C("+
   str(int(N-G))+","+str(int(k-j))+")/C("+
   str(int(N))+","+str(int(k))+")")
  q=1
  for i in range(int(k)):
    q=q*(G-i)/(N-i)
  print("all "+str(int(k))+" of color="+fr(q))

def addfor():
  print("How many to ADD for a prob")
  k=num("# of target items now: ")
  o=num("# of other items now: ")
  p=num("wanted prob (1/5): ")
  t=k/p
  print("total needed="+fr(t))
  print("ADD others="+fr(t-k-o))

def decibel():
  print("d=10*log(I/10^-12)")
  c=input("1:know d  2:know I ? ")
  if c=="1":
    d=num("decibels d= ")
    ex=d/10-12
    print("I=10^("+fr(ex)+")")
    print("I="+str(10**ex))
  else:
    I=num("intensity I= ")
    print("d="+fr(10*log10(I/1e-12)))

def sines():
  print("Law of Sines (angles deg)")
  A=num("angle A= ")
  B=num("angle B= ")
  C=180-A-B
  print("angle C="+fr(C))
  w=input("known side opposite A/B/C? ").upper()
  s=num("that side length= ")
  ang={"A":A,"B":B,"C":C}
  o=ang[w]
  for k in "ABC":
    v=s*sind(ang[k])/sind(o)
    print("side "+k.lower()+"="+fr(v))
    print("  ="+fr(s)+"sin"+fr(ang[k])+"/sin"+fr(o))

def cosines():
  print("Law of Cosines")
  c=input("1:SAS find side 2:SSS angle? ")
  if c=="1":
    a=num("side a= ")
    b=num("side b= ")
    C=num("angle between= ")
    print("side="+fr(sqrt(a*a+b*b-2*a*b*cosd(C))))
  else:
    a=num("side a= ")
    b=num("side b= ")
    c2=num("side c (opposite)= ")
    x=(a*a+b*b-c2*c2)/(2*a*b)
    print("angle C="+fr(degrees(acos(x))))

def wavg():
  print("Weighted avg (count 0 ends)")
  t=0;s=0
  while True:
    n=num("count: ")
    if n==0:
      break
    v=num("value each: ")
    t=t+n;s=s+n*v
  print("total="+fr(s)+" items="+fr(t))
  print("AVERAGE="+fr(s/t))
  print("tip: 50% more than x => 1.5x")

def polygon():
  print("Regular polygon")
  n=num("number of sides n= ")
  s=num("side (0 if unknown)= ")
  ap=num("apothem center->mid (0?)= ")
  t=radians(180/n)
  if s==0:
    s=2*ap*tan(t)
  if ap==0:
    ap=s/(2*tan(t))
  print("side="+fr(s)+" apothem="+fr(ap))
  print("AREA=(n/2)(side)(apothem)")
  print("    ="+fr(n/2*s*ap))
  print("interior angle="+fr(180*(n-2)/n))
  print("angle sum="+fr(180*(n-2)))

def triineq():
  a=num("side a= ")
  b=num("side b= ")
  print(fr(abs(a-b))+" < c < "+fr(a+b))

def circle():
  print("Circle (deg)")
  r=num("radius (diam/2)= ")
  t=num("central angle/arc deg= ")
  print("chord=2r*sin(t/2)")
  print("     ="+fr(2*r)+"sin"+fr(t/2)+"="+fr(2*r*sind(t/2)))
  print("arc length="+fr(2*pi*r*t/360))
  print("sector area="+fr(pi*r*r*t/360))
  print("inscribed angle="+fr(t/2))
  print("other arc="+fr(360-t))
  print("circ="+fr(2*pi*r)+" area="+fr(pi*r*r))

def linprog():
  print("Min/Max over inequalities")
  print("each: a*x+b*y (< or >) c")
  print("x>=-2 -> a=1 b=0 > c=-2")
  m=int(num("# inequalities: "))
  C=[]
  for i in range(m):
    print("#"+str(i+1))
    a=num(" a= ");b=num(" b= ")
    o=input(" < or > ? ")
    c=num(" c= ")
    if o.strip()==">":
      a=-a;b=-b;c=-c
    C.append((a,b,c))
  p=num("objective: x coef= ")
  q=num("objective: y coef= ")
  V=[]
  for i in range(m):
    for j in range(i+1,m):
      a1,b1,c1=C[i];a2,b2,c2=C[j]
      d=a1*b2-a2*b1
      if abs(d)<1e-12:
        continue
      x=(c1*b2-c2*b1)/d
      y=(a1*c2-a2*c1)/d
      if all(a*x+b*y<=c+1e-9 for a,b,c in C):
        V.append((x,y))
  if not V:
    print("no corners found");return
  R=[]
  for x,y in V:
    v=p*x+q*y
    R.append(v)
    print("("+fr(x)+","+fr(y)+") -> "+fr(v))
  print("MIN="+fr(min(R))+" MAX="+fr(max(R)))

def ratio():
  print("a:b = p:q and b:c = r:s")
  p=num("p= ");q=num("q= ")
  r=num("r= ");s=num("s= ")
  a=p*r;b=q*r;c=q*s
  print("a="+fr(a)+" b="+fr(b)+" c="+fr(c))
  x=input("expr in a,b,c (blank skip): ")
  if x:
    D=dict(E);D["a"]=a;D["b"]=b;D["c"]=c
    print("= "+fr(float(eval(x,D))))

def calc():
  print("Expression evaluator")
  print("set vars like a=10**3 then")
  print("expr like log(a**2*b). q=quit")
  D=dict(E)
  while True:
    x=input("> ")
    if x=="q" or x=="":
      return
    try:
      if "=" in x and "==" not in x:
        k,v=x.split("=",1)
        D[k.strip()]=eval(v,D)
        print(k.strip()+"="+fr(float(D[k.strip()])))
      else:
        print(fr(float(eval(x,D))))
    except Exception as er:
      print("err",er)

def radical():
  print("k*root_n(N * x^p) -> one root")
  print("multiply radicands first")
  print("ex 2*cbrt(2x)*cbrt(x): k=2")
  print("n=3 N=2*1 p=1+1")
  k=num("outside coef k= ")
  n=int(num("root index n= "))
  N=num("number inside N= ")
  p=int(num("x power inside p= "))
  t=k**n*N
  s="x^"+str(p) if p>1 else ("x" if p==1 else "")
  print("= root"+str(n)+"("+fr(t)+s+")")

def quad():
  print("ax^2+bx+c=0")
  a=num("a= ");b=num("b= ");c=num("c= ")
  d=b*b-4*a*c
  print("discriminant="+fr(d))
  if d>=0:
    print("x="+fr((-b+sqrt(d))/(2*a)))
    print("x="+fr((-b-sqrt(d))/(2*a)))
  else:
    print("x="+fr(-b/(2*a))+" +/- "+fr(sqrt(-d)/(2*a))+"i")
  print("sum roots="+fr(-b/a)+" product="+fr(c/a))
  h=-b/(2*a)
  print("vertex=("+fr(h)+","+fr(a*h*h+b*h+c)+")")

def points():
  x1=num("x1= ");y1=num("y1= ")
  x2=num("x2= ");y2=num("y2= ")
  print("dist="+fr(sqrt((x2-x1)**2+(y2-y1)**2)))
  print("mid=("+fr((x1+x2)/2)+","+fr((y1+y2)/2)+")")
  if x2==x1:
    print("vertical: x="+fr(x1))
  else:
    m=(y2-y1)/(x2-x1)
    print("slope="+fr(m)+" perp="+(fr(-1/m) if m else "undef"))
    print("y="+fr(m)+"x+"+fr(y1-m*x1))

def maxpct():
  print("2 groups, max % of smaller")
  print("group with a trait")
  T=num("total people= ")
  D=num("group1 has how many more= ")
  p=num("% overall w/ trait (25)= ")
  g2=(T-D)/2;g1=g2+D
  t=T*p/100
  print("group1="+fr(g1)+" group2="+fr(g2))
  print("with trait="+fr(t))
  print("MAX % group2="+fr(100*min(t,g2)/g2))
  print("MAX % group1="+fr(100*min(t,g1)/g1))

T=[("Fraction+rest",fracpart),("Mean/Median",stats),
 ("Board cuts",cuts),("P(A or B)",prob),
 ("Draw no-replace",draw),("Add for prob",addfor),
 ("Decibel/log",decibel),("Law of Sines",sines),
 ("Law of Cosines",cosines),("Weighted avg",wavg),
 ("Polygon area",polygon),("Tri side range",triineq),
 ("Circle/chord",circle),("Min/Max ineq",linprog),
 ("Ratio chain",ratio),("Calc w/ vars",calc),
 ("Radical combine",radical),("Quadratic",quad),
 ("2 points/line",points),("Max % group",maxpct)]

def menu():
  while True:
    for i in range(0,len(T),2):
      a=str(i+1)+" "+T[i][0]
      a=a+" "*max(1,17-len(a))
      if i+1<len(T):
        a=a+str(i+2)+" "+T[i+1][0]
      print(a[:32])
    c=input("pick # (0 quit): ")
    if c=="0":
      break
    try:
      T[int(c)-1][1]()
    except Exception as er:
      print("error:",er)
    pause()

menu()
