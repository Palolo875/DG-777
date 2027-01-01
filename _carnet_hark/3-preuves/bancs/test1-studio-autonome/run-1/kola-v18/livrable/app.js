(function () {
  var barre = document.querySelector(".barre-mobile");
  var heroAction = document.getElementById("action-principale");
  if (!barre || !heroAction || !("IntersectionObserver" in window)) return;
  var obs = new IntersectionObserver(function (entries) {
    var visible = entries[0] && entries[0].isIntersecting;
    barre.hidden = visible;
  }, { threshold: 0.4 });
  obs.observe(heroAction);
})();
