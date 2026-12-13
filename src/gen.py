import json, html, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i18n import L, FB
BASE='https://latinsamurai.com/runway-bali/'
ORDER=['en','ja','zh','ko','fr','de']
HL={'en':'en','ja':'ja','zh':'zh-Hans','ko':'ko','fr':'fr','de':'de'}
tpl=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'template.html')).read()
out=sys.argv[1]
def url(l): return BASE if l=='en' else BASE+l+'/'
for l in ORDER:
    d=L[l]; p='' if l=='en' else '../'
    alts='\n'.join(f'<link rel="alternate" hreflang="{HL[x]}" href="{url(x)}">' for x in ORDER)+f'\n<link rel="alternate" hreflang="x-default" href="{BASE}">'
    ld={"@context":"https://schema.org","@type":"LodgingBusiness","name":"Runway Bali","url":url(l),"description":html.unescape(d['desc']),
        "image":[BASE+'img/hero.jpg',BASE+'img/pool-walk.jpg',BASE+'img/terraces.jpg',BASE+'img/bedroom.jpg',BASE+'img/night.jpg'],
        "address":{"@type":"PostalAddress","addressLocality":"Sidemen","addressRegion":"Bali","addressCountry":"ID"},
        "telephone":"+62 822-3516-5395","email":"runwaysidemen@gmail.com","priceRange":"IDR 4,000,000 per night",
        "checkinTime":"15:00","checkoutTime":"11:00","sameAs":["https://www.instagram.com/runway_bali/"],
        "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Private infinity pool","Breakfast included","Whole villa, private"]],
        "inLanguage":HL[l]}
    ogloc={'en':'en_GB','ja':'ja_JP','zh':'zh_CN','ko':'ko_KR','fr':'fr_FR','de':'de_DE'}[l]
    head=f'''<link rel="canonical" href="{url(l)}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Runway Bali">
<meta property="og:title" content="{d['title']}">
<meta property="og:description" content="{d['desc']}">
<meta property="og:url" content="{url(l)}">
<meta property="og:image" content="{BASE}img/pool-walk.jpg">
<meta property="og:locale" content="{ogloc}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f3ee">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'''
    facts=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in d['facts'])
    langs=''.join(f'<a href="{p}{"" if x=="en" else x+"/"}" hreflang="{HL[x]}" lang="{HL[x]}"'+(' aria-current="page"' if x==l else '')+f'>{L[x]["name"]}</a>' for x in ORDER)
    j=d['js']
    if j['suffix']:
        T=f"{{loc:'{d['loc']}',langName:'{d['langName']}',guests:n=>n+'{j['g1']}',nights:n=>n+'{j['n1']}',e1:'{j['e1']}',e2:'{j['e2']}',copy:'{d['copy']}',copied:'{j['copied']}',blocked:'{j['blocked']}'}}"
    else:
        T=f"{{loc:'{d['loc']}',langName:'{d['langName']}',guests:n=>n+' '+(n>1?'{j['gn']}':'{j['g1']}'),nights:n=>n+' '+(n>1?'{j['nn']}':'{j['n1']}'),e1:'{j['e1']}',e2:'{j['e2']}',copy:'{d['copy']}',copied:'{j['copied']}',blocked:'{j['blocked']}'}}"
    T=T.replace("’","\\u2019")
    sf,nf=FB.get(l,('',''))
    s=tpl
    rep=dict(d); rep.update(lang=HL[l],head=head,facts=facts,langs=langs,T=T,p=p,seriffb=sf,sansfb=nf)
    for k,v in rep.items():
        if isinstance(v,str): s=s.replace('{{'+k+'}}',v)
    assert '{{' not in s, [x for x in s.split('{{')[1:3]]
    dst=out if l=='en' else os.path.join(out,l); os.makedirs(dst,exist_ok=True)
    open(os.path.join(dst,'index.html'),'w').write(s)
# sitemap
sm=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for l in ORDER:
    sm.append(f'  <url><loc>{url(l)}</loc>'+''.join(f'<xhtml:link rel="alternate" hreflang="{HL[x]}" href="{url(x)}"/>' for x in ORDER)+f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/><changefreq>monthly</changefreq></url>')
sm.append('</urlset>')
open(os.path.join(out,'sitemap.xml'),'w').write('\n'.join(sm)+'\n')
print('built',out)
