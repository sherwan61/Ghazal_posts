# Rebuild index.html from src.html: inlines the font and logo layers. Run: python3 build.py  (needs /tmp/fonts/fonts.css and /tmp/brand/m_*.png, or the assets/ copies)
import base64,os
d=os.path.dirname(os.path.abspath(__file__));a=lambda f:os.path.join(d,'assets',f)
b=lambda f:base64.b64encode(open(a(f),'rb').read()).decode()
t=open(os.path.join(d,'src.html')).read().replace('/*FONTS*/',open(a('fonts.css')).read()).replace('/*MWORD*/',b('m_word.png')).replace('/*MGOLD*/',b('m_gold.png'))
open(os.path.join(d,'index.html'),'w').write(t)
