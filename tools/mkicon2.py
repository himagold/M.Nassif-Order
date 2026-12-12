from PIL import Image, ImageDraw
logo=Image.open('/home/user/logo.png').convert('RGBA')
def icon(sz,frac,out):
    S=1024
    bg=Image.new('RGB',(S,S),'#1b344d'); d=ImageDraw.Draw(bg)
    for y in range(S):
        t=y/S; c=tuple(int(a+(b-a)*t) for a,b in zip((0x1b,0x34,0x4d),(0x26,0x4e,0x76))); d.line([(0,y),(S,y)],fill=c)
    h=int(S*frac); w=int(logo.width*h/logo.height); L=logo.resize((w,h),Image.LANCZOS)
    bg.paste(L,((S-w)//2,(S-h)//2),L)
    bg.resize((sz,sz),Image.LANCZOS).save(out)
icon(512,.74,'pwa/icon-512.png'); icon(192,.74,'pwa/icon-192.png'); icon(180,.74,'pwa/apple-touch-icon.png'); icon(512,.56,'pwa/icon-maskable-512.png')
