import sys;from PIL import Image
ts=sys.argv[2].split(',');n=8;r=-(-len(ts)//n);c=Image.new('RGB',(n*300,r*530),'white')
for k,t in enumerate(ts): c.paste(Image.open(f'stills/h01_{float(t):g}.png'.replace('.','_',f'{float(t):g}'.count('.'))).convert('RGB').resize((297,528)),((k%n)*300,(k//n)*530))
c.save(sys.argv[1],quality=90)
