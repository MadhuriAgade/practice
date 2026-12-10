async function demo () {
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch ("https://127.0.0:8000/add", {
        method: "POST",
        headers: {
            "Content-Type":"application/json",
        },
        body: JSON.stringify({
            num1: num1,
            num2: num2,
        }),
    });
    const data = await response.json();
    console.log(data.result);
}

function demo(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    
}
