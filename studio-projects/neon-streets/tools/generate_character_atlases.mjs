function generateAtlas(enemy){
  const W=192,H=192,C=8;
  const palette=enemy?{outline:"#191625",skin:"#b97859",light:"#f0b18b",shade:"#804836",hair:"#382535",cloth:"#923f59",dark:"#4e293f",rim:"#ef8593",shirt:"#33323e",pants:"#3d394f",pantsLight:"#62617d",shoe:"#342837",sole:"#9f8e94",glove:"#3a2537"}:{outline:"#111827",skin:"#c68c65",light:"#f1c39c",shade:"#835444",hair:"#242538",cloth:"#24777e",dark:"#19444f",rim:"#69e2d7",shirt:"#cfddd8",pants:"#303d61",pantsLight:"#52688b",shoe:"#28354a",sole:"#d0dce0",glove:"#195b61"};
  // Coordinates in a 96x96 authoring grid, doubled at import. Pivot (48,84).
  const pose=(o={})=>({hip:[47,60],neck:[47,36],head:[50,27],farE:[38,49],farF:[48,50],nearE:[55,49],nearF:[64,43],farK:[39,71],farS:[37,84],nearK:[55,71],nearS:[58,84],...o});
  const shift=(p,dx,dy)=>Object.fromEntries(Object.entries(p).map(([k,v])=>[k,[v[0]+dx,v[1]+dy]]));
  const frames=[];
  const add=(name,p)=>frames.push({name,p});
  for(let i=0;i<4;i++){let b=[0,-1,-2,-1][i];let p=shift(pose(),0,b);p.farS=[37,84];p.nearS=[58,84];add("idle",p)}
  for(let i=0;i<8;i++){let a=[-11,-8,0,8,11,8,0,-8][i],lift=[0,0,0,3,4,2,0,0][i],b=-[0,1,2,1,0,1,2,1][i];let p=shift(pose(),0,b);p.nearK=[53+a*.45,70];p.nearS=[49+a,84-lift];p.farK=[43-a*.45,71];p.farS=[47-a,84-[4,2,0,0,0,0,0,3][i]];p.nearE=[56-a*.4,49];p.nearF=[62-a*.6,48];p.farE=[38+a*.4,48];p.farF=[45+a*.6,46];add("walk",p)}
  add("jump",pose({hip:[47,58],nearK:[59,66],nearS:[53,76],farK:[36,67],farS:[42,77],nearF:[66,36],farF:[46,35]}));add("jump",pose({hip:[47,57],nearK:[62,61],nearS:[54,73],farK:[37,68],farS:[40,78],nearF:[66,31],farF:[42,38]}));add("jump",pose({hip:[48,62],neck:[50,41],head:[54,32],nearK:[57,73],nearS:[61,84],farK:[38,73],farS:[36,84]}));
  for(let attack=0;attack<6;attack++){
    const wind=pose({hip:[45,60],neck:[43,37],head:[45,27],nearE:[33,48],nearF:[36,40],farF:[56,43]});
    let strike;
    if(attack<=2)strike=pose({hip:[50,60],neck:[54,38],head:[57,29],nearE:[66,41],nearF:[82+attack*2,39],farE:[44,51],farF:[54,48],nearK:[59,72],nearS:[64,84],farK:[40,72],farS:[34,84]});
    else if(attack===3||attack===4)strike=pose({hip:[46,59],neck:[40,38],head:[43,29],nearK:[64,54],nearS:[87,51],farK:[42,72],farS:[37,84],nearE:[54,48],nearF:[61,39],farF:[35,46]});
    else strike=pose({hip:[48,59],neck:[48,37],head:[50,27],nearE:[64,42],nearF:[83,34],farE:[30,42],farF:[12,34],nearK:[61,72],nearS:[66,84],farK:[36,72],farS:[29,84]});
    add("attack"+attack,wind);add("attack"+attack,strike);add("attack"+attack,pose({hip:[48,61],neck:[50,40],head:[53,31],nearF:[66,47],farF:[44,47]}));
  }
  add("grab",pose({nearE:[62,43],nearF:[76,42],farE:[55,48],farF:[71,47]}));
  add("throw",pose({nearE:[57,34],nearF:[68,22],farF:[55,25]}));add("throw",pose({hip:[51,60],neck:[55,42],head:[61,34],nearE:[69,43],nearF:[85,48],farF:[76,51]}));add("throw",pose({neck:[53,42],head:[57,33],nearF:[66,53]}));
  add("hit",pose({hip:[46,61],neck:[37,39],head:[33,30],nearE:[49,45],nearF:[61,36],farF:[23,41]}));add("hit",pose({neck:[42,39],head:[43,30],nearF:[59,48]}));
  add("down",pose({hip:[48,77],neck:[29,77],head:[17,76],nearE:[31,81],nearF:[42,82],farE:[26,70],farF:[15,69],nearK:[61,78],nearS:[79,84],farK:[63,72],farS:[77,76]}));
  add("getup",pose({hip:[45,73],neck:[38,58],head:[35,49],nearE:[44,70],nearF:[55,81],farF:[27,80],nearK:[59,70],nearS:[65,84],farK:[35,76],farS:[29,84]}));
  add("getup",pose({hip:[47,66],neck:[44,46],head:[46,36],nearE:[56,59],nearF:[63,55],farF:[37,57],nearK:[59,75],nearS:[61,84],farK:[38,74],farS:[35,84]}));
  add("getup",pose());
  add("thrown",pose({hip:[47,58],neck:[36,43],head:[27,36],nearE:[49,34],nearF:[57,24],farF:[18,46],nearK:[65,54],nearS:[76,64],farK:[54,69],farS:[66,78]}));
  const r=n=>Math.round(n);
  const poly=(pts,c)=>`<polygon points="${pts.map(p=>p.map(r).join(",")).join(" ")}" fill="${c}"/>`;
  const rect=(x,y,w,h,c)=>`<rect x="${r(x)}" y="${r(y)}" width="${w}" height="${h}" fill="${c}"/>`;
  function segment(a,b,w,c,hi,shadow){
    let dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy)||1,n=[-dy/len,dx/len];
    const q=(p,k)=>[p[0]+n[0]*k,p[1]+n[1]*k];
    let h=w/2;
    return poly([q(a,-h-1),q(a,h+1),q(b,h+1),q(b,-h-1)],palette.outline)+poly([q(a,-h),q(a,h),q(b,h),q(b,-h)],c)+poly([q(a,-h),q(a,-h+2),q(b,-h+2),q(b,-h)],hi)+poly([q(a,h-2),q(a,h),q(b,h),q(b,h-2)],shadow);
  }
  function boot(s){let x=s[0],y=s[1];return poly([[x-5,y-8],[x+3,y-8],[x+9,y-3],[x+9,y],[x-6,y],[x-7,y-3]],palette.outline)+poly([[x-4,y-7],[x+2,y-7],[x+7,y-3],[x-5,y-3]],palette.shoe)+rect(x-5,y-2,13,2,palette.sole)+rect(x+1,y-5,4,1,palette.rim)}
  function fist(f){let x=f[0],y=f[1];return poly([[x-5,y-5],[x+4,y-5],[x+6,y-2],[x+6,y+4],[x-4,y+5],[x-6,y+2]],palette.outline)+rect(x-4,y-4,8,7,palette.glove)+rect(x-3,y-3,6,2,palette.rim)+rect(x+4,y-1,1,3,palette.skin)}
  function figure(p){
    let {hip:h,neck:n,head:a,farE:fe,farF:ff,nearE:ne,nearF:nf,farK:fk,farS:fs,nearK:nk,nearS:ns}=p;
    let dx=h[0]-n[0],dy=h[1]-n[1],len=Math.hypot(dx,dy)||1,side=[dy/len,-dx/len];
    const at=(base,k,t=0)=>[base[0]+side[0]*k+dx/len*t,base[1]+side[1]*k+dy/len*t];
    let shoulderL=at(n,-10,3),shoulderR=at(n,10,4);
    let s=segment(shoulderL,fe,9,palette.dark,palette.cloth,palette.outline)+segment(fe,ff,7,palette.shade,palette.skin,palette.outline)+fist(ff);
    s+=segment(h,fk,11,palette.pants,palette.pantsLight,palette.outline)+segment(fk,fs,9,palette.pants,palette.pantsLight,palette.outline)+boot(fs);
    s+=segment(h,nk,13,palette.pants,palette.pantsLight,palette.outline)+segment(nk,ns,10,palette.pants,palette.pantsLight,palette.outline)+boot(ns);
    s+=poly([at(n,-13,-1),at(n,12,-1),at(n,15,7),at(h,10,2),at(h,-10,2),at(n,-14,9)],palette.outline);
    s+=poly([at(n,-11,0),at(n,11,0),at(n,13,7),at(h,9,0),at(h,-9,0),at(n,-12,8)],palette.cloth);
    s+=poly([at(n,-3,1),at(n,6,2),at(h,4,-2),at(h,-3,-2)],palette.shirt);
    s+=poly([at(n,-11,2),at(n,-4,2),at(h,-4,0),at(h,-9,0)],palette.dark);
    s+=poly([at(n,10,2),at(n,12,7),at(h,8,0),at(h,7,-3)],palette.dark);
    s+=poly([at(n,-11,1),at(n,-4,1),at(n,-7,4),at(n,-11,5)],palette.rim);
    s+=poly([at(h,-9,-3),at(h,9,-3),at(h,9,0),at(h,-9,0)],palette.outline);
    s+=poly([at(h,1,-3),at(h,4,-3),at(h,4,-1),at(h,1,-1)],palette.rim);
    s+=segment(n,[a[0],a[1]+7],8,palette.skin,palette.light,palette.shade);
    let x=a[0],y=a[1];
    s+=poly([[x-9,y-8],[x-5,y-12],[x+5,y-11],[x+10,y-6],[x+10,y+3],[x+7,y+9],[x-5,y+9],[x-9,y+4]],palette.outline);
    s+=poly([[x-7,y-7],[x-3,y-10],[x+5,y-9],[x+8,y-5],[x+8,y+4],[x+5,y+7],[x-4,y+7],[x-7,y+3]],palette.skin);
    s+=poly([[x-7,y-7],[x-3,y-10],[x+5,y-9],[x+8,y-5],[x+2,y-5],[x-1,y-2],[x-6,y-1]],palette.hair);
    s+=rect(x-5,y-8,6,2,enemy?"#a95b67":"#465064");
    s+=rect(x+3,y-3,4,2,palette.outline)+rect(x+4,y-2,2,1,palette.light)+rect(x+6,y+1,3,2,palette.light)+rect(x+3,y+5,4,1,palette.shade)+rect(x-6,y+2,2,4,palette.shade);
    s+=segment(shoulderR,ne,11,palette.cloth,palette.rim,palette.dark)+segment(ne,nf,8,palette.skin,palette.light,palette.shade)+fist(nf);
    return s;
  }
  const rows=Math.ceil(frames.length/C);
  let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${W*C}" height="${H*rows}" viewBox="0 0 ${96*C} ${96*rows}" shape-rendering="crispEdges">`;
  for(let i=0;i<frames.length;i++){svg+=`<g transform="translate(${i%C*96} ${Math.floor(i/C)*96})">${figure(frames[i].p)}</g>`}
  return {svg:svg+"</svg>",frames:frames.map(f=>f.name),rows};
}
import {writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
for(const [name,enemy] of [["hero",false],["brawler",true]]){
 const result=generateAtlas(enemy);
 writeFileSync(fileURLToPath(new URL("../assets/characters/"+name+".svg",import.meta.url)),result.svg);
}
