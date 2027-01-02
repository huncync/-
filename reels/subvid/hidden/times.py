import json,sys;d=json.load(open('out/cues.json'));Q=d['Q'];a={'A':('h1','b3'),'B':('s1t','s1e'),'C':('s2t','s2e'),'D':('s3t','s3e'),'E':('z1','e2')}[sys.argv[1]];n=int(sys.argv[2]);x,y=Q[a[0]][0]-.1,Q[a[1]][1]+(.3 if a[1]!='e2' else 2)
print(','.join(f'{x+(y-x)*(k+.5)/n:.2f}'.rstrip('0').rstrip('.') for k in range(n)))
