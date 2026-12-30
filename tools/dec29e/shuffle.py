"""Dec 29 (fifth job): every chapter of all 8 games in a new random order, using mix() from dec22c. Do not run again unless Misty asks."""
import re,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dec22c'))
from mix import rw,mix
if __name__=='__main__':
    for f in ['fairies-through-the-ages','fairy-boutique','fairytales','rainbow-ribbon-fairies','rainbow-ribbons','ribbon-hunt-2','ribbon-hunt-candy-fairies','ribbon-hunt']: rw(f+'.html',mix)
    rw('sw.js',lambda s:re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-78";   // Dec 29: every chapter of every game in a new mixed-up order',s))
