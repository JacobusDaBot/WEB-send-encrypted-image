var image = document.getElementById("pic1")
body = document.getElementById("body")




var icurrent = 0

function myFunction() {
    setInterval(function() {
        try {
            document.getElementById("pic1").src = "geeks.png";
        } catch {}
        /* if (icurrent == 0) {
                     document.getElementById("pic1").src = "geeks.png";
                     icurrent = 1
                 } else {
                     document.getElementById("pic1").src = "bird.png";
                     icurrent = 0
                 }*/

        console.log("f");

    }, 1);

}