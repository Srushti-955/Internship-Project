let time = 60;

setInterval(() => {
    let t = document.getElementById("timer");
    if(t){
        if(time > 0){
            time--;
            t.innerText = time;
        }
    }
}, 1000);