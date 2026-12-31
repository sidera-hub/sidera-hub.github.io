(function(){
  "use strict";
  const doc=document, body=doc.body, lang=body.dataset.lang==="tr"?"tr":"en", tr=lang==="tr", root=body.dataset.root||"./", page=body.dataset.page||"home";
  const data=window.SIDERA_CATALOG||[], get=v=>v&&typeof v==="object"?(v[lang]||v.en||""):v||"";
  const text=(en,t)=>tr?t:en, esc=v=>String(v??"").replace(/[&<>"']/g,ch=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
  const X="https://github.com/sidera-hub", founder="https://nfilizak.github.io"+(tr?"/tr/":"/"), full="Statistical Inference and Data Exploration for Research in Astronomy";
  function link(l,path=""){
    const p=(l==="tr"?"tr/":"")+path;
    return root+p+(location.protocol==="file:"?"index.html":"");
  }
  const home=link(lang), coursePath=id=>"courses/"+id+"/", alternate=lang==="tr"?"en":"tr";
  const route=page==="course"?coursePath(body.dataset.course):page==="article"?(body.dataset.path||""):"";
  const langSwitch=link(alternate,body.dataset.altPath||route);
  const icon=()=>'<span class="logomark" aria-hidden="true"></span>';
  function header(){
    const exists=doc.getElementById("site-header");
    if(!exists)return;
    exists.innerHTML='<header class="header"><div class="wrap header-inner"><a class="logo" href="'+home+'" aria-label="SIDERA '+text("home","ana sayfa")+'">'+icon()+'<span class="wordmark">SIDERA</span></a><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">'+text("Menu","Menü")+'</button><nav class="header-nav" id="site-nav" aria-label="'+text("Main navigation","Ana menü")+'"><a '+(page==="course"?'class="active" ':'')+'href="'+home+'#courses">'+text("Courses","Dersler")+'</a><a href="'+home+'#about">'+text("About","Hakkımızda")+'</a><a href="'+home+'#community">'+text("Community","Topluluk")+'</a></nav><div class="lang" aria-label="'+text("Language","Dil")+'">'+(tr?'<a href="'+langSwitch+'" hreflang="en" lang="en" aria-label="English">EN</a><span class="current" aria-current="true">TR</span>':'<span class="current" aria-current="true">EN</span><a href="'+langSwitch+'" hreflang="tr" lang="tr" aria-label="Türkçe">TR</a>')+'</div></div></header>';
    const btn=exists.querySelector(".menu-toggle"),nav=exists.querySelector(".header-nav");
    btn.addEventListener("click",()=>{const on=nav.classList.toggle("open");btn.setAttribute("aria-expanded",String(on));});
    nav.addEventListener("click",e=>{if(e.target.closest("a")){nav.classList.remove("open");btn.setAttribute("aria-expanded","false");}});
  }
  function footer(){
    const f=doc.getElementById("site-footer");if(!f)return;
    f.innerHTML='<footer class="footer"><div class="wrap footer-grid"><div><strong class="f-brand">SIDERA</strong><p>'+full+'</p><p style="margin-top:8px">'+text("From data to discovery.","Veriden keşfe.")+'</p></div><div class="footer-links"><strong>'+text("Explore","Keşfet")+'</strong><a href="'+home+'#courses">'+text("Courses","Dersler")+'</a><a href="'+home+'#about">'+text("About SIDERA","SIDERA hakkında")+'</a><a href="'+link(lang,"credits/")+'">'+text("Credits and Licenses","Kaynaklar ve Lisanslar")+'</a><a href="'+link("en","acknowledgements/")+'" hreflang="en">'+text("Thanks to Our Data Providers","Veri Sağlayıcılara Teşekkürler")+'</a><a href="'+X+'" target="_blank" rel="noopener">GitHub</a></div><div><strong>'+text("Founder & educator","Kurucu ve eğitmen")+'</strong><p><a href="'+founder+'" target="_blank" rel="noopener">Dr. Nurten Filiz Ak</a><br>'+text("Department of Astronomy and Space Sciences, Erciyes University","Erciyes Üniversitesi, Astronomi ve Uzay Bilimleri Bölümü")+'</p></div></div></footer>';
  }
  function chips(vals){if(!vals||!vals.length)return '';return '<div class="chips">'+vals.map(v=>'<span class="chip">'+esc(v)+'</span>').join("")+'</div>'}
  function status(s){return s==="published"?'<span class="status ready">'+text("Available","Hazır")+'</span>':'<span class="status pending">'+text("In preparation","Hazırlanıyor")+'</span>'}
  function card(c){
    const on=c.status==="published", title=esc(get(c.title));
    return '<article class="course-card '+(on?"available":"")+(c.featured?" featured":"")+'"><div class="card-visual"><canvas data-kind="'+esc(c.kind)+'" aria-hidden="true"></canvas></div><div class="card-content"><h3>'+(on?'<a href="'+link(lang,coursePath(c.id))+'">'+title+'</a>':title)+'</h3><p>'+esc(get(c.description))+'</p>'+chips(get(c.topics))+'<div class="card-bottom">'+(c.featured?'<span class="status ready">'+text("Introductory lesson available","Giriş dersi hazır")+'</span>':status(c.status))+(on?'<a class="btn primary small" href="'+link(lang,coursePath(c.id))+'">'+text("View course","Derse git")+'</a>':'')+'</div></div></article>';
  }
  function homePage(){
    const m=doc.getElementById("main");
    m.innerHTML='<section class="hero"><div class="hero-bg" role="img" aria-label="'+text("Illustrative galaxy against a deep star field","Temsili bir galaksi ve derin yıldız alanı")+'"></div><div class="wrap hero-inner"><div class="hero-content"><p class="eyebrow">'+text("Open learning in astronomy","Astronomide açık eğitim")+'</p><h1>'+text("From data to discovery.","Veriden keşfe.")+'</h1><p class="sub">'+text("Explore the Universe through its data. Learn astronomy, statistical inference and scientific computing with practical lessons and interactive examples.","Evreni verileriyle keşfedin. Astronomiyi, istatistiksel çıkarımı ve bilimsel hesaplamayı uygulamalı dersler ve etkileşimli örneklerle öğrenin.")+'</p><div class="buttons"><a class="btn light" href="#courses">'+text("Explore courses","Dersleri keşfet")+'</a><a class="btn ghost" href="'+link(lang,"courses/astroda27-winter-school/")+'">'+text("AstroDA27 Winter School","AstroDA27 Winter School")+'</a></div><p class="acronym">'+full+'</p></div></div></section><div class="wrap home-body"><section id="courses" aria-labelledby="courses-title"><div class="section-head"><div><h2 id="courses-title">'+text("Courses","Dersler")+'</h2><p>'+text("Choose a subject and follow a learning pathway. New lessons will be added as the material is prepared.","Bir konu seçin ve öğrenme yolunu takip edin. Materyaller hazırlandıkça yeni dersler eklenecek.")+'</p></div></div><div class="course-grid">'+data.map(card).join("")+'</div></section><div class="learning-path"><section class="about-panel" id="about"><p class="eyebrow">'+text("How to learn","Öğrenme yaklaşımımız")+'</p><h2>'+text("Learn by doing","Yaparak öğren")+'</h2><p>'+text("SIDERA brings together astronomical concepts, statistical thinking and practical computing. The material is designed to support students with different backgrounds.","SIDERA astronomik kavramları, istatistiksel düşünmeyi ve uygulamalı programlamayı bir araya getirir. İçerikler farklı akademik geçmişlere sahip öğrencileri desteklemek için hazırlanır.")+'</p><div class="method-list"><div class="method"><strong>'+text("Read the lesson","Dersi oku")+'</strong><span>'+text("Follow clear explanations, equations and scientific figures.","Açıklamaları, denklemleri ve bilimsel grafikleri incele.")+'</span></div><div class="method"><strong>'+text("Explore the data","Veriyi keşfet")+'</strong><span>'+text("Change parameters and see what the measurements mean.","Parametreleri değiştir ve ölçümlerin anlamını gör.")+'</span></div><div class="method"><strong>'+text("Run the notebooks","Defterleri çalıştır")+'</strong><span>'+text("Apply methods in Jupyter or Google Colab when a notebook is available.","Bir Jupyter defteri varsa yöntemleri Jupyter veya Google Colab'da uygula.")+'</span></div></div></section><section class="about-panel" id="community"><p class="eyebrow">'+text("Community","Topluluk")+'</p><h2>'+text("Science grows when shared","Bilim paylaştıkça büyür")+'</h2><p>'+text("SIDERA is a growing open-learning initiative founded by Dr. Nurten Filiz Ak. The GitHub organisation provides a home for its learning materials and future contributions.","SIDERA, Dr. Nurten Filiz Ak tarafından başlatılan, gelişmekte olan bir açık öğrenme girişimidir. GitHub organizasyonu eğitim materyalleri ve gelecekteki katkılar için ortak bir alan sunar.")+'</p><p>'+text("A discussion space and contribution guidelines can be added as the community develops.","Topluluk geliştikçe tartışma alanı ve katkı yönergeleri eklenebilir.")+'</p><div class="buttons" style="margin-top:20px"><a class="btn primary" href="'+X+'" target="_blank" rel="noopener">'+text("Visit SIDERA on GitHub","SIDERA GitHub sayfası")+'</a><a class="btn" href="'+founder+'" target="_blank" rel="noopener">'+text("About the founder","Kurucu hakkında")+'</a></div></section></div></div>';
    drawVisuals();
  }
  function lessonCard(c,lesson,i){
    const on=lesson.status==="published", ext=lesson.status==="external";
    const type=lesson.type==="interactive"?text("Interactive lesson","Etkileşimli ders"):lesson.type==="notebook"?text("Notebook lesson","Jupyter dersi"):lesson.type==="guide"?text("Preparation","Hazırlık"):text("Lesson","Ders");
    let buttons="", note="";
    if(on){
      buttons='<a class="btn primary" href="'+link(lang,lesson.path)+'">'+text("Open lesson","Dersi aç")+'</a>';
      if(lesson.colab)buttons+='<a class="btn" href="'+esc(get(lesson.colab))+'" target="_blank" rel="noopener">'+text("Run in Colab","Colab'da çalıştır")+'</a>';
      if(lesson.notebook)buttons+='<a class="btn" href="'+root+esc(get(lesson.notebook))+'" download>'+text("Download notebook","Defteri indir")+'</a>';
      if(lesson.package)buttons+='<a class="btn" href="'+root+esc(get(lesson.package))+'" download>'+text("Course package (.zip)","Ders paketi (.zip)")+'</a>';
    }else if(ext){
      buttons='<a class="btn primary" href="'+esc(lesson.externalUrl)+'" target="_blank" rel="noopener">'+text("Read original (Turkish)","Mevcut dersi oku")+'</a>';
      if(lesson.colab)buttons+='<a class="btn" href="'+esc(lesson.colab)+'" target="_blank" rel="noopener">'+text("Run in Colab","Colab'da çalıştır")+'</a>';
      if(lesson.github)buttons+='<a class="btn" href="'+esc(lesson.github)+'" target="_blank" rel="noopener">'+text("Source notebook","Kaynak defter")+'</a>';
      note='<p class="resource-note">'+text("Currently hosted on Dr. Filiz Ak’s personal website; the notebook and lesson are in Turkish. It will be migrated to SIDERA later.","Şu anda Dr. Filiz Ak'ın kişisel sayfasında yayımlanıyor. Daha sonra SIDERA'ya taşınacak.")+'</p>';
    }
    return '<article class="lesson-card '+(on?"current":"")+'"><div class="lesson-number" aria-hidden="true">'+(c.lessons.some(x=>x.core)?(lesson.core?c.lessons.filter(x=>x.core).indexOf(lesson)+1:"✦"):String(i+1).padStart(2,"0"))+'</div><div><div class="lesson-top"><span class="lesson-type">'+type+'</span><span class="chip">'+(on?text("On SIDERA","SIDERA'da"):ext?text("External resource","Dış kaynak"):text("In preparation","Hazırlanıyor"))+'</span></div><h3>'+esc(get(lesson.title))+'</h3><p>'+esc(get(lesson.description))+'</p>'+chips([get(lesson.level),get(lesson.data)].filter(Boolean))+(buttons?'<div class="buttons">'+buttons+'</div>':'')+note+'</div></article>';
  }
  function coursePage(){
    const m=doc.getElementById("main"), c=data.find(x=>x.id===body.dataset.course);
    if(!c){m.innerHTML='<div class="wrap home-body"><h1>'+text("Course not found","Ders bulunamadı")+'</h1><a class="btn primary" href="'+home+'#courses">'+text("Back to courses","Derslere dön")+'</a></div>';return}
    const ls=c.lessons||[], hosted=ls.filter(x=>x.status==="published").length, external=ls.filter(x=>x.status==="external").length;
    m.innerHTML='<section class="course-head"><div class="wrap"><div class="crumbs"><a href="'+home+'">'+text("Home","Ana sayfa")+'</a><span>/</span><a href="'+home+'#courses">'+text("Courses","Dersler")+'</a></div><p class="eyebrow">'+(c.featured?text("Winter school","Kış okulu"):text("Learning pathway","Öğrenme yolu"))+'</p><h1>'+esc(get(c.title))+'</h1><p>'+esc(get(c.overview||c.description))+'</p><div class="course-meta"><span>'+esc(get(c.level))+'</span><span>'+hosted+' '+text(hosted===1?"lesson on SIDERA":"lessons on SIDERA","SIDERA dersi")+'</span>'+(external?'<span>'+external+' '+text("linked existing lesson","bağlantılı mevcut ders")+'</span>':'')+'</div></div></section><div class="wrap course-layout"><div class="course-main"><h2>'+text("Start learning","Öğrenmeye başla")+'</h2><p>'+(c.intro?esc(get(c.intro)):text("Follow the lessons in order. The first module introduces the astronomical quantities used throughout the course.","Dersleri sırayla takip edin. İlk modül, eğitim boyunca kullanılacak astronomik ölçümleri ve nicelikleri tanıtır."))+'</p><div class="lesson-stack">'+ls.map((l,i)=>lessonCard(c,l,i)).join("")+'</div>'+(c.roadmap?'<section class="roadmap"><h2>'+text("Planned topics","Planlanan konular")+'</h2><p>'+text("A provisional outline; further lessons will be added when the materials are organised.","Geçici konu başlıkları; materyaller düzenlendikçe yeni dersler eklenecek.")+'</p><ul>'+get(c.roadmap).map(v=>'<li><span>'+esc(v)+'</span><small>'+text("Planned","Planlanıyor")+'</small></li>').join("")+'</ul></section>':'')+'</div><aside class="aside"><div class="aside-box"><h3>'+text("Who is this course for?","Bu ders kimler için?")+'</h3><p>'+esc(get(c.prerequisite))+'</p></div><div class="aside-box"><h3>'+text("What you need","Neye ihtiyacınız var?")+'</h3><ul><li>'+text("A web browser for the interactive lesson","Etkileşimli ders için web tarayıcısı")+'</li><li>'+text("A Jupyter or Colab environment for notebooks","Defterler için Jupyter veya Colab ortamı")+'</li></ul></div><div class="aside-box"><h3>'+text("Course educator","Dersin eğitmeni")+'</h3><p><a href="'+founder+'" style="text-decoration:underline" target="_blank" rel="noopener">Dr. Nurten Filiz Ak</a><br>'+text("Erciyes University","Erciyes Üniversitesi")+'</p></div></aside></div>';
  }
  function articlePage(){
    const c=data.find(x=>x.id===body.dataset.course), target=doc.getElementById("article-nav");
    if(!target)return;
    let content='<a class="btn" href="'+link(lang,coursePath(body.dataset.course||"astrostatistics"))+'">'+text("Back to course","Derse dön")+'</a>';
    if(c){let i=c.lessons.findIndex(x=>x.id===body.dataset.lesson),next=c.lessons[i+1];if(next&&next.status==="published")content+='<a class="btn primary" href="'+link(lang,next.path)+'">'+text("Next lesson","Sonraki ders")+'</a>';else if(next&&next.externalUrl)content+='<a class="btn primary" href="'+esc(next.externalUrl)+'" target="_blank" rel="noopener">'+text("Next lesson (external)","Sonraki ders (dış kaynak)")+'</a>'}
    target.innerHTML=content;
  }
  // Copy button at the top right of every code block (not on outputs).
  function copyButtons(){
    const copyIcon='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/></svg>', okIcon='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>', label=text("Copy code","Kodu kopyala"), done=text("Copied","Kopyalandı");
    const live=doc.createElement("span");live.className="sr-only";live.setAttribute("aria-live","polite");body.appendChild(live);
    const write=t=>navigator.clipboard&&window.isSecureContext?navigator.clipboard.writeText(t):new Promise((ok,no)=>{const a=doc.createElement("textarea");a.value=t;a.style.cssText="position:fixed;opacity:0";body.appendChild(a);a.select();const r=doc.execCommand("copy");a.remove();r?ok():no()});
    doc.querySelectorAll(".notebook .highlight, .notebook .text_cell_render pre").forEach(el=>{
      if(el.tagName==="PRE"&&el.closest(".highlight"))return;
      const box=doc.createElement("div");box.className="code-box";el.parentNode.insertBefore(box,el);box.appendChild(el);
      const b=doc.createElement("button");b.type="button";b.className="copy-code";b.title=label;b.setAttribute("aria-label",label);b.innerHTML=copyIcon;box.appendChild(b);
      let timer;
      b.addEventListener("click",()=>write(el.innerText.replace(/\n+$/,"")+"\n").then(()=>{b.innerHTML=okIcon;b.classList.add("done");b.title=done;live.textContent=done;clearTimeout(timer);timer=setTimeout(()=>{b.innerHTML=copyIcon;b.classList.remove("done");b.title=label;live.textContent=""},1800)}).catch(()=>{const r=doc.createRange();r.selectNodeContents(el);const g=getSelection();g.removeAllRanges();g.addRange(r)}));
    });
  }
  // Illustration-only miniature data plots. No dependencies or network calls.
  function drawVisuals(){
    doc.querySelectorAll("canvas[data-kind]").forEach(el=>{
      const W=620,H=125, ctx=el.getContext("2d");el.width=W*2;el.height=H*2;ctx.scale(2,2);
      const rng=n=>{let v=Math.sin(n*12.9898+28.75)*43758.5453;return v-Math.floor(v)};
      const alpha=(c,a)=>c+a;
      ctx.strokeStyle="#b2d4e014";ctx.lineWidth=1;
      for(let x=20;x<W;x+=34){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke()}
      for(let y=15;y<H;y+=24){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}
      const line=(points,col,w=1.5)=>{ctx.strokeStyle=col;ctx.lineWidth=w;ctx.beginPath();points.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.stroke()};
      const g=(x,m,s)=>Math.exp(-.5*((x-m)/s)**2);
      const seq=Array.from({length:400},(_,i)=>i/(399));
      switch(el.dataset.kind){
      case "spectrum":{
        const xs=seq.map(t=>[20+580*t,83+20*t-18*g(t,.17,.014)-41*g(t,.34,.018)-24*g(t,.57,.015)-32*g(t,.71,.023)-9*g(t,.9,.012)+2*(rng(t*1000)-.5)]);
        line(xs.map(([x,y])=>[x,125-y]),"#91dcd5",2.3);
        line(seq.map(t=>[20+580*t,21+13*t+14*g(t,.21,.018)+11*g(t,.42,.015)+20*g(t,.6,.024)+17*g(t,.78,.021)]),"#e8bb7b",1.35);
        break}
      case "balmer":{                             // Balmer sıçraması ve çizgileri olan temsili tayf
        const jump=.17, f=t=>(t<jump?.62+.9*t:1-.62*(t-jump)**1.15)-[[.25,.004],[.285,.005],[.345,.006],[.475,.008],[.9,.011]].reduce((s,[m,w])=>s+.5*g(t,m,w),0);
        const pts=Array.from({length:900},(_,i)=>i/899).map(t=>[20+580*t,112-92*f(t)]);
        line(pts,"#91dcd5",2);line([.02,.98].map(t=>[20+580*t,112]),"#e8bb7b88",1);
        break}
      case "winter":{
        const f=t=>66-25*Math.sin(t*4*Math.PI+.53)-10*Math.sin(t*8*Math.PI+.2);
        line(seq.map(t=>[22+576*t,f(t)]),"#91dcd5",2.3);
        for(let i=0;i<58;i++){
          let t=(i+.5)/58,x=22+576*t,y=f(t)+(rng(i+218)-.5)*16,err=4+rng(i+100)*5;
          ctx.strokeStyle="#e8bb7ba8";ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x,y-err);ctx.lineTo(x,y+err);ctx.stroke();
          ctx.fillStyle="#f4c884";ctx.beginPath();ctx.arc(x,y,2.25,0,Math.PI*2);ctx.fill();
        }break}
      case "scatter":{
        [[.25,.35,"#7bd0c9"],[.53,.64,"#f3bb78"],[.74,.28,"#a1a5df"]].forEach(([cx,cy,col],j)=>{ctx.fillStyle=col;for(let i=0;i<75;i++){let t=j*175+i,x=W*(cx+(rng(t+11)-.5)*.26),y=H*(cy+(rng(t+177)-.5)*.48);ctx.globalAlpha=.35+rng(t+151)*.55;ctx.beginPath();ctx.arc(x,y,1.5+1.1*rng(t+123),0,Math.PI*2);ctx.fill()}});ctx.globalAlpha=1;break}
      case "code":{
        for(let j=0;j<7;j++){let y=17+j*14,start=55+(j%3)*17;[["#89aac8",35+rng(j+12)*35],["#7bd0c9",30+rng(j+24)*63],["#d7a67d",24+rng(j+45)*46]].forEach(([col,len])=>{ctx.fillStyle=col+"b8";ctx.fillRect(start,y,len,4);start+=len+8})}
        line(seq.map(t=>[330+t*270,65-25*Math.sin(t*7)*Math.exp(-t*.5)+5*Math.sin(t*30)]),"#8ad8d5",2);break}
      default:{
        for(let i=0;i<370;i++){let x=rng(i+177)*W,y=rng(i+222)*H;ctx.fillStyle=i%9===0?"#e8ba79":"#a9dbe3";ctx.globalAlpha=.2+rng(i+875)*.65;ctx.beginPath();ctx.arc(x,y,.6+rng(i+66)*1.45,0,Math.PI*2);ctx.fill()}ctx.globalAlpha=1;
        for(let t of [[380,57,15],[160,73,10],[495,34,9]]){ctx.strokeStyle="#9bdad9a0";ctx.beginPath();ctx.arc(t[0],t[1],t[2],0,Math.PI*2);ctx.stroke();line([[t[0]-4,t[1]],[t[0]+4,t[1]]],"#d5eceb",1);line([[t[0],t[1]-4],[t[0],t[1]+4]],"#d5eceb",1)}
      }}
    });
  }
  header();
  if(page==="home")homePage();else if(page==="course")coursePage();else if(page==="article"){articlePage();copyButtons();}
  footer();
  const stats=doc.createElement("script");stats.src=root+"assets/analytics.js";body.appendChild(stats);   // ziyaret sayımı
})();
