const form = document.getElementById("chatForm");
const input = document.getElementById("message");
const loading = document.getElementById("loading");
const sendBtn = document.getElementById("sendBtn");
const chatBox = document.getElementById("chatBox");

// Auto Scroll

function scrollBottom(){

    chatBox.scrollTop = chatBox.scrollHeight;

}

window.onload = function(){

    scrollBottom();

    input.focus();

}

// Form Submit

form.addEventListener("submit",function(){

    loading.style.display="block";

    sendBtn.disabled=true;

    sendBtn.innerHTML="...";

});

// Prevent Empty

form.addEventListener("submit",function(e){

    if(input.value.trim()==""){

        e.preventDefault();

    }

});

// Auto Focus

window.onclick=function(){

    input.focus();

};

// Enter Key

input.addEventListener("keydown",function(e){

    if(e.key==="Enter"){

        form.submit();

    }

});

// Scroll every second

setInterval(scrollBottom,300);