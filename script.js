/*
AI Resume Builder JavaScript
*/


// Show alert when resume is generated

function resumeCreated(){

    alert(
        "Your AI Resume is being generated!"
    );

}



// Live Resume Preview

function updatePreview(){

    let name =
    document.getElementById("name").value;


    let preview =
    document.getElementById("previewName");


    if(preview){

        preview.innerHTML=name;

    }

}



// Character Counter

function countCharacters(id,output){


    let text =
    document.getElementById(id).value;


    document.getElementById(output).innerHTML =
    text.length + " characters";


}



// Dark Mode Feature

function darkMode(){


    document.body.classList.toggle(
        "dark"
    );


}