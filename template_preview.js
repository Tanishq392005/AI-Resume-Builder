const templates =
document.querySelectorAll(".template-card input");


templates.forEach(template=>{


template.addEventListener(
"change",
function(){


document.body.className =
this.value;


});


});