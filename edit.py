#!/usr/bin/env python3
import io, sys
src = io.open("index.html", encoding="utf-8").read()
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"expected {n}, found {c}: {old[:80]!r}"
    src = src.replace(old, new)

# 1. meta description + og + favicon
rep('<meta name="description" content="Shadow Store: dark streetwear in black, charcoal and olive, oversized fits and full outfits.">',
'''<meta name="description" content="Shadow Store: oversized hoodies, sweatshirts and sweatpants in essential colors. Prices in EGP.">
<meta property="og:title" content="Shadow Store"><meta property="og:description" content="Shadow Store: oversized hoodies, sweatshirts and sweatpants in essential colors. Prices in EGP."><meta property="og:type" content="website"><meta property="og:url" content="https://hustleup-studio.github.io/shadow-store/"><meta property="og:image" content="https://hustleup-studio.github.io/shadow-store/assets/logo.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Shadow Store"><meta name="twitter:image" content="https://hustleup-studio.github.io/shadow-store/assets/logo.jpg"><link rel="icon" type="image/png" href="assets/favicon.png">''')

# 2. CSS additions
rep('.pc.ph{pointer-events:none}',
'''.pc.ph{pointer-events:none}.btn.wapp{background:#1fbf59;color:#04120a;border:none;font-weight:700;line-height:1.3;padding:12px 18px;display:flex;flex-direction:column;align-items:center;gap:2px;text-decoration:none;cursor:pointer}.btn.wapp:hover{filter:brightness(1.07)}.btn.wapp small{font-weight:600;font-size:12.5px;opacity:.85}.vsw{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 10px}.vsw button{width:28px;height:28px;border-radius:50%;border:2px solid var(--line);padding:0;cursor:pointer}.vsw button.on{border-color:var(--acc);box-shadow:0 0 0 3px var(--bg),0 0 0 5px var(--acc)}''')

# 3. nav logo image
rep('<a class="logo" href="#top" style="color:inherit;text-decoration:none"><span data-copy="brand">Shadow Store</span></a>',
'<a class="logo" href="#top" style="color:inherit;text-decoration:none;display:flex;align-items:center;gap:10px"><img src="assets/logo.jpg" alt="Shadow Store" width="36" height="36" style="width:36px;height:36px;object-fit:cover;border-radius:8px;flex:none"><span data-copy="brand">Shadow Store</span></a>')

# 4. CATS + START seeds
rep('const CATS=["T-shirts","Pants","Watches","Caps","Sneakers"];',
'const CATS=["Hoodies","Sweatshirts","Sweatpants"];')
rep('const START=[];', '''const START=[
{id:11,name:"Shadow Hoodie Set",cat:"Hoodies",price:0,stock:0,img:"assets/hoodie-set-brown.jpg",desc:"Boxy-fit hoodie with matching sweatpants. Heavyweight cotton.",badge:"",sizes:["M","L","XL","XXL"],charts:["hoodie","pants"],vars:[{c:"Brown",hex:"#4a3328",img:"assets/hoodie-set-brown.jpg"},{c:"Black",hex:"#1d1d1f",img:"assets/hoodie-set-black.jpg"},{c:"White",hex:"#f0ede6",img:"assets/hoodie-set-white.jpg"},{c:"Teal",hex:"#0f5a52",img:"assets/hoodie-set-teal.jpg"},{c:"Burgundy",hex:"#5e1f26",img:"assets/hoodie-set-burgundy.jpg"},{c:"Pink",hex:"#e9b8c3",img:"assets/hoodie-set-pink.jpg"},{c:"Beige",hex:"#d8ccb7",img:"assets/hoodie-set-beige.jpg"}]},
{id:12,name:"Shadow Hoodie",cat:"Hoodies",price:0,stock:0,img:"assets/hoodie-navy.jpg",desc:"Boxy-fit heavyweight hoodie.",badge:"",sizes:["M","L","XL","XXL"],charts:["hoodie"],vars:[{c:"Navy",hex:"#1d2a4a",img:"assets/hoodie-navy.jpg"},{c:"Lilac",hex:"#c4a2df",img:"assets/hoodie-lilac.jpg"},{c:"Black",hex:"#1d1d1f",img:"assets/hoodie-black.jpg"}]},
{id:13,name:"Shadow Crewneck Set",cat:"Sweatshirts",price:0,stock:0,img:"assets/crewneck-set-burgundy.jpg",desc:"Boxy-fit crewneck sweatshirt with matching sweatpants.",badge:"",sizes:["M","L","XL","XXL"],charts:["sweatshirt","sweatshirt2","pants"],vars:[{c:"Burgundy",hex:"#5e1f26",img:"assets/crewneck-set-burgundy.jpg"},{c:"Light Blue",hex:"#a7c7e7",img:"assets/crewneck-set-lightblue.jpg"},{c:"Dark Brown",hex:"#392920",img:"assets/crewneck-set-darkbrown.jpg"}]},
{id:14,name:"Shadow Sweatpants",cat:"Sweatpants",price:0,stock:0,img:"assets/hoodie-set-brown.jpg",desc:"Relaxed heavyweight sweatpants.",badge:"",sizes:["L","XL","2XL"],charts:["pants"],vars:[{c:"Brown",hex:"#4a3328",img:"assets/hoodie-set-brown.jpg"},{c:"Black",hex:"#1d1d1f",img:"assets/hoodie-set-black.jpg"},{c:"White",hex:"#f0ede6",img:"assets/hoodie-set-white.jpg"},{c:"Teal",hex:"#0f5a52",img:"assets/hoodie-set-teal.jpg"},{c:"Burgundy",hex:"#5e1f26",img:"assets/hoodie-set-burgundy.jpg"},{c:"Pink",hex:"#e9b8c3",img:"assets/hoodie-set-pink.jpg"},{c:"Beige",hex:"#d8ccb7",img:"assets/hoodie-set-beige.jpg"}]}
];''')

# 5. marquee
rep('<span>T-SHIRTS</span><span>\u25c6</span><span>PANTS</span><span>\u25c6</span><span>WATCHES</span><span>\u25c6</span><span>CAPS</span><span>\u25c6</span><span>SNEAKERS</span><span>\u25c6</span>',
'<span>HOODIES</span><span>\u25c6</span><span>SWEATSHIRTS</span><span>\u25c6</span><span>SWEATPANTS</span><span>\u25c6</span>')

# 6. card badge + price + colour count
rep("${p.stock<1?'<span class=\"badge\">Sold out</span>':p.badge?`<span class=\"badge\">${esc(p.badge)}</span>`:\"\"}",
"${p.price<1?'<span class=\"badge\">Coming soon</span>':p.stock<1?'<span class=\"badge\">Sold out</span>':p.badge?`<span class=\"badge\">${esc(p.badge)}</span>`:\"\"}")
rep('<span class="pr">${money(p.price)}</span></div>${partsLine(p)}',
'<span class="pr">${p.price>0?money(p.price):"Price soon"}</span></div>${partsLine(p)}')
rep('<b>${esc(p.name)}</b><small>${esc(p.cat)}</small></div>',
'<b>${esc(p.name)}</b><small>${esc(p.cat)}${p.vars&&p.vars.length>1?" \u00b7 "+p.vars.length+" colours":""}</small></div>')

# 7. version bumps
src = src.replace('if(DBV==4)items=j[0].data.items', 'if(DBV==5)items=j[0].data.items')
src = src.replace('track:TRACK,eta:ETA,v:4}', 'track:TRACK,eta:ETA,v:5}')
src = src.replace('if(JSON.stringify(g)!==JSON.stringify(TRACK)||DBV!=4){TRACK=g;DBV=4;',
'if(JSON.stringify(g)!==JSON.stringify(TRACK)||DBV!=5){TRACK=g;DBV=5;')
src = src.replace('sh_items.v3', 'sh_items.v5')

# 8. fake stats zeroed
rep('const rev=[3.2,4.1,3.8,5.6,6.4,8.1,7.3]', 'const rev=[0,0,0,0,0,0,0]')

# 9. COPY_DEF wording + WhatsApp number
rep('herop:"Heavyweight silhouettes in black, charcoal and olive. Cut oversized, built to last."',
'herop:"Heavyweight fabrics, boxy cuts, essential colors."')
rep('shopp:"T-shirts, pants, watches, caps and sneakers. Cut oversized, clean lines."',
'shopp:"Oversized hoodies, sweatshirts and sweatpants in essential colors."')
rep('footnote:"Prices in EGP.",wa:""', 'footnote:"Prices in EGP.",wa:"201150252142"')

# 10. title
rep(r'document.title=(SITE.brand||"SHADOW")+" \u2014 "+(SITE.hero2||"")',
'document.title=SITE.brand||"Shadow Store"')

# 11. cart drawer WhatsApp button (bilingual), keeps Order on site
rep('<button class="btn pri" style="width:100%;justify-content:center" id="co">Checkout</button>',
'<button class="btn wapp" style="width:100%;justify-content:center" id="co">Order faster on WhatsApp<br><small>\u0644\u0644\u0637\u0644\u0628 \u0627\u0644\u0623\u0633\u0631\u0639 \u0648\u0627\u062a\u0633\u0627\u0628</small></button>')

# 12. add() carries colour
rep('function add(id,size,part){part=part==null?-1:part;const p=P(id);if(!p||p.stock<1)return;const l=cart.find(c=>c.id==id&&c.size==size&&(c.part==null?-1:c.part)==part);l?l.q++:cart.push({id,size,q:1,part});SV("sh_cart.v2",cart);renderCart();toast(p.name+" added to bag")}',
'function add(id,size,part,col){part=part==null?-1:part;const p=P(id);if(!p||p.stock<1)return;const l=cart.find(c=>c.id==id&&c.size==size&&(c.part==null?-1:c.part)==part&&c.col==col);l?l.q++:cart.push({id,size,q:1,part,col});SV("sh_cart.v2",cart);renderCart();toast(p.name+" added to bag")}')
rep('return{p,n:t?t.n+" ("+p.name+")":(p.parts?p.name+" (full set)":p.name),price:t?t.price:p.price}};',
'return{p,n:(t?t.n+" ("+p.name+")":(p.parts?p.name+" (full set)":p.name))+(c.col?" \u00b7 "+c.col:""),price:t?t.price:p.price}};')
rep('<br><small>Size ${c.size}</small><br>', '<br><small>Size ${c.size}${c.col?" \u00b7 "+esc(c.col):""}</small><br>')

# 13. openP replacement + size charts
i = src.index('function openP(id){')
j = src.index('/* lookbook + look panel */')
new_openp = '''const CHARTS={hoodie:{t:"Hoodie \\u00b7 boxy fit (cm)",cols:["Size","A","B"],rows:[["M","60","68"],["L","62","69"],["XL","64","70"],["XXL","66","71"]]},sweatshirt:{t:"Sweatshirt \\u00b7 boxy fit (cm)",cols:["Size","A","B"],rows:[["M","60","68"],["L","62","69"],["XL","64","70"],["XXL","66","71"]]},sweatshirt2:{t:"Sweatshirt \\u00b7 long cut (cm)",cols:["Size","A","B"],rows:[["M","72","60"],["L","74","62"],["XL","76","64"],["XXL","77","66"]]},pants:{t:"Sweatpants (cm)",cols:["Size","B","C"],rows:[["L","32","104"],["XL","34","106"],["2XL","36","108"]]}};
function chartHtml(p){const ids=(p.charts&&p.charts.length)?p.charts:(p.chart?[p.chart]:[]);if(!ids.length)return"";return '<details class="acc"><summary>Size guide (cm)</summary>'+ids.map(cid=>{const c=CHARTS[cid];if(!c)return"";return `<p style="font-size:12px;color:var(--mut);margin:8px 0 4px">${c.t}</p><table class="stt"><tr>${c.cols.map(h=>`<th>${h}</th>`).join("")}</tr>${c.rows.map(r=>`<tr>${r.map(x=>`<td>${x}</td>`).join("")}</tr>`).join("")}</table>`}).join("")+'<p style="font-size:12px;color:var(--mut);margin-top:6px">Boxy oversized cut. Size down for a closer fit.</p></details>'}
function openP(id,vi0){const p=P(id);if(!p)return;let vi=vi0||0;const sizes=(p.sizes&&p.sizes.length)?p.sizes:["M","L","XL","XXL"];let sz=sizes[0];const m=$("#md");
const cur=()=>((p.vars&&p.vars[vi])||{});
const curSrc=()=>imgSrc({img:cur().img||p.img});
const noPrice=!(p.price>0);
m.innerHTML=`<button class="ib x" data-close2>\u2715</button><div class="mg"><div class="tilt"><div class="ti" id="ti"><img src="${curSrc()}" alt="${esc(p.name)}"><div class="gl"></div></div></div><div class="mi"><span class="tag">${esc(p.cat)}</span><h2>${esc(p.name)}</h2><p style="color:var(--mut)">${esc(p.desc||"")}</p><div class="pr">${noPrice?"Price to be announced":money(p.price)}</div>${(p.vars&&p.vars.length>1)?`<small style="color:var(--mut)">Colour: <b id="vcn">${esc(cur().c||"")}</b></small><div class="vsw">${p.vars.map((v,i)=>`<button class="${i==vi?"on":""}" data-v="${i}" title="${esc(v.c)}" aria-label="${esc(v.c)}" style="background:${esc(v.hex||"#999")}"></button>`).join("")}</div>`:""}<small style="color:var(--mut)">${p.stock>0?p.stock+" in stock":"Availability is confirmed when you order"} \u00b7 Size</small><div class="sz">${sizes.map(s=>`<button class="${s==sz?"on":""}" data-s="${s}">${s}</button>`).join("")}</div>${chartHtml(p)}<details class="acc"><summary>Care</summary><p>Wash cold with similar colours. Do not tumble dry.</p></details><details class="acc"><summary>Delivery</summary><p>We confirm each order on WhatsApp or by phone. Follow your order status and delivery estimate under Track order.</p></details><button class="btn wapp" style="width:100%;justify-content:center;margin-top:12px" id="wao">Order faster on WhatsApp<br><small>\u0644\u0644\u0637\u0644\u0628 \u0627\u0644\u0623\u0633\u0631\u0639 \u0648\u0627\u062a\u0633\u0627\u0628</small></button><button class="btn pri" style="width:100%;justify-content:center;margin-top:8px" id="ad" ${p.stock<1?"disabled":""}>Add to bag</button></div></div>`;
const _zi=m.querySelector("#ti img");if(_zi){_zi.style.cursor="zoom-in";_zi.onclick=()=>openZoom(_zi.src)}
m.classList.add("open");ov(true);m.querySelector("[data-close2]").onclick=closeAll;
m.querySelectorAll("[data-s]").forEach(b=>b.onclick=()=>{sz=b.dataset.s;m.querySelectorAll("[data-s]").forEach(x=>x.classList.toggle("on",x==b))});
m.querySelectorAll("[data-v]").forEach(b=>b.onclick=()=>{openP(id,+b.dataset.v)});
$("#wao").onclick=()=>{const c=cur();const t="Hi "+(SITE.cname||"Shadow Store")+", I'm interested in the "+p.name+(c.c?" in "+c.c:"")+" (size "+sz+")."+(noPrice?" What is the price?":"");window.open("https://wa.me/"+waDigits()+"?text="+encodeURIComponent(t),"_blank")};
$("#ad").onclick=()=>{add(id,sz,-1,cur().c||"");closeAll();openCart()};
const ti=$("#ti");const mv=e=>{const r=ti.getBoundingClientRect(),x=((e.touches?e.touches[0].clientX:e.clientX)-r.left)/r.width,y=((e.touches?e.touches[0].clientY:e.clientY)-r.top)/r.height;ti.style.transform=`rotateY(${(x-.5)*22}deg) rotateX(${(.5-y)*22}deg)`;ti.style.setProperty("--mx",x*100+"%");ti.style.setProperty("--my",y*100+"%")};
ti.onmousemove=mv;ti.ontouchmove=mv;ti.onmouseleave=()=>ti.style.transform=""}
'''
src = src[:i] + new_openp + src[j:]

io.open("index.html", "w", encoding="utf-8").write(src)
print("edits applied, size", len(src))
