<script>
/* Mobile: keep the active step tab visible in the horizontally scrolling tab row. */
(function(){var bar=document.getElementById('bar');if(!bar)return;
 function show(){if(window.innerWidth>640)return;var on=bar.querySelector('button.on');if(!on)return;
  var l=on.offsetLeft-12,r=on.offsetLeft+on.offsetWidth+12;
  if(l<bar.scrollLeft||r>bar.scrollLeft+bar.clientWidth){var t=Math.max(0,on.offsetLeft-(bar.clientWidth-on.offsetWidth)/2);try{bar.scrollTo({left:t,behavior:'smooth'})}catch(e){bar.scrollLeft=t}}}
 new MutationObserver(function(){setTimeout(show,30)}).observe(bar,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});
 setTimeout(show,200)})();
</script>