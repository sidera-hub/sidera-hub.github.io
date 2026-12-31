/* Cloudflare Web Analytics: ziyaret sayımı. Bütün sayfalar bu dosyayı kullanır; kod değişirse yalnızca burayı değiştirin.
   Yalnızca yayındaki sitede çalışır; kendi bilgisayarınızdaki önizlemeler sayılmaz. */
(function(){
  if(location.hostname!=="sidera-hub.github.io")return;
  const s=document.createElement("script");
  s.type="module";
  s.src="https://static.cloudflareinsights.com/beacon.min.js";
  s.setAttribute("data-cf-beacon",'{"token": "a316e285bba54dc5b81d33a827ca51a1"}');
  document.body.appendChild(s);
})();
