# Lists the spirits of the 2000 history files that are still active in the 2020 start. Run from the mod folder.
import re,glob,os,sys,collections
sys.path.insert(0,'herramientas'); import politica_2020_gen as P, politica_2020 as T
MD='../Millennium-Dawn-2.0.3'
cat={};mods={}
for base in(MD,'.'):
	for f in glob.glob(base+'/common/ideas/*.txt'):
		for k,_,v in P.parse(P.read(f)):
			if k=='ideas':
				for c,_,w in v:
					if isinstance(w,list):
						for i,_,z in w:
							if isinstance(z,list): cat[i]=c; mods[i]=os.path.basename(f)
loc={}
for lg in('english',):
	for f in glob.glob(f'{MD}/localisation/{lg}/**/*.yml',recursive=True):
		for m in re.finditer(r'(?m)^\s*([\w.]+):\d*\s*"(.*)"',P.read(f)): loc.setdefault(m[1],m[2])
own={t for t in (l.split('|')[0] for l in T.COUNTRIES.split('\n')) if len(t)==3}
res={}
def walk(l,add,rem):
	for k,_,v in l:
		if k=='add_ideas':
			for x in ([v] if isinstance(v,str) else [a[0] for a in v]): add.append(x)
		elif k=='add_timed_idea' : add.append(next(a[2] for a in v if a[0]=='idea'))
		elif k=='remove_ideas':
			for x in ([v] if isinstance(v,str) else [a[0] for a in v]): rem.append(x)
		elif k=='swap_ideas':
			for a in v: (rem if a[0]=='remove_idea' else add).append(a[2])
		elif isinstance(v,list) and k not in('limit',) and not re.fullmatch('[A-Z]{3}',k or '') : walk(v,add,rem)
cnt=collections.Counter()
for f in glob.glob('history/countries/*.txt'):
	t=os.path.basename(f)[:3]
	if t not in own: continue
	tree=P.parse(P.read(f)); add=[];rem=[]
	walk(tree,add,rem)
	left=[i for i in dict.fromkeys(add) if i not in rem and cat.get(i) in('country','hidden_ideas',None)]
	res[t]=left; cnt.update(left)
common={i for i,n in cnt.items() if n>5}
print('comunes:',sorted((n,i) for i,n in cnt.items() if n>5)[::-1])
print(sum(len([i for i in v if i not in common]) for v in res.values()))
for t in sorted(res):
	x=[i for i in res[t] if i not in common]
	if x: print(t,'; '.join(f'{i}={loc.get(i,"?")[:34]}' for i in x))
