const form=document.getElementById("shorten-form")
const original_url=document.getElementById("original-url")
const result = document.getElementById("result");
const short_url = document.getElementById("short-url");
const copy_btn=document.getElementById("copy-btn")

result.style.display = "none";

form.addEventListener('submit',async function(e){
    e.preventDefault()
    const url = original_url.value;
    short_url.value=""
    copy_btn.textContent="Copy"
    const req = await fetch("http://127.0.0.1:5000/api/shorten",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            url:url
        })
    })
    const data= await req.text()
    short_url.value=data

    result.style.display="block"
})

copy_btn.addEventListener('click',function(e){
    navigator.clipboard.writeText(short_url.value)
    copy_btn.textContent="Copied !"

})

