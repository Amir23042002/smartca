const sendBtn = document.getElementById("sendBtn");
const input = document.getElementById("message");
const output = document.getElementById("output");

sendBtn.addEventListener("click", async () => {
    const text = input.value.trim();
    if (!text) {
        alert("Kuch likho pehle");
        return;
    }

    output.innerText = "⏳ Processing...";

    try {
        const response = await fetch("http://127.0.0.1:8000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: text
            })
        });

        if (!response.ok) {
            throw new Error("API error");
        }

        const data = await response.json();

        output.innerText = data.reply || JSON.stringify(data, null, 2);

    } catch (err) {
        console.error(err);
        output.innerText = "❌ Backend connect nahi ho raha (check API)";
    }
});
