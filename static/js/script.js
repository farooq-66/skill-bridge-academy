console.log("SkillBridge Academy Website Loaded");
window.onscroll = function(){

    makeSticky();

};


let navbar = document.getElementById("navbar");


let sticky = navbar.offsetTop;


function makeSticky(){

    if(window.scrollY >= sticky){

        navbar.classList.add("sticky");

    }

    else{

        navbar.classList.remove("sticky");

    }

}
// Animated Counter

let counters = document.querySelectorAll(".counter");

counters.forEach(counter => {

    counter.innerText = "0";

    let target = +counter.getAttribute("data-target");

    let count = 0;


    let updateCounter = setInterval(()=>{

        count += target / 100;


        if(count < target){

            counter.innerText = Math.ceil(count);

        }

        else{

            counter.innerText = target;
            clearInterval(updateCounter);

        }


    },20);


});
// Scroll To Top Button

let topBtn = document.getElementById("topBtn");


window.onscroll = function(){

    if(document.documentElement.scrollTop > 300){

        topBtn.style.display = "block";

    }

    else{

        topBtn.style.display = "none";

    }

};



topBtn.onclick = function(){

    window.scrollTo({

        top:0,

        behavior:"smooth"

    });

};
// Contact Form Validation

// Contact Form Validation

// Contact Form Validation

let contactForm = document.getElementById("contactForm");

if(contactForm){

    contactForm.addEventListener("submit", function(event){

        event.preventDefault();


        let name = document.getElementById("name").value.trim();

        let email = document.getElementById("email").value.trim();

        let subject = document.getElementById("subject").value.trim();

        let message = document.getElementById("message").value.trim();


        let emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;


        if(name === "" || email === "" || subject === "" || message === ""){

            document.getElementById("formMessage").innerHTML =
            `
            <div class="alert alert-danger">
            ⚠ Please fill all fields
            </div>
            `;

        }


        else if(!emailPattern.test(email)){


            document.getElementById("formMessage").innerHTML =
            `
            <div class="alert alert-warning">
            ⚠ Please enter a valid email address
            </div>
            `;

        }


        else{


            document.getElementById("formMessage").innerHTML =
            `
            <div class="alert alert-success">
            ✅ Message sent successfully!
            </div>
            `;


            contactForm.reset();

        }


    });

}
// Scroll Reveal Animation

const sections = document.querySelectorAll(".hidden-section");


const observer = new IntersectionObserver((entries)=>{


    entries.forEach((entry)=>{


        if(entry.isIntersecting){

            entry.target.classList.add("show-section");

        }


    });


});


sections.forEach((section)=>{

    observer.observe(section);

});