from PIL import Image
logo=Image.open('/home/user/logo.png').convert('RGBA')
mn=logo.crop((50,74,205,192)); mn=mn.crop(mn.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
# make letters pure white keeping alpha
w=Image.new('RGBA',mn.size,(255,255,255,255)); w.putalpha(mn.getchannel('A')); mn=w
def icon(sz,frac,out):
    S=1024; bg=Image.new('RGBA',(S,S),(27,52,77,255))
    tw=int(S*frac); th=int(mn.height*tw/mn.width); L=mn.resize((tw,th),Image.LANCZOS)
    bg.alpha_composite(L,((S-tw)//2,(S-th)//2))
    bg.convert('RGB').resize((sz,sz),Image.LANCZOS).save(out)
icon(512,.62,'pwa/icon-512.png'); icon(192,.62,'pwa/icon-192.png'); icon(180,.62,'pwa/apple-touch-icon.png'); icon(512,.48,'pwa/icon-maskable-512.png')
print(mn.size)
