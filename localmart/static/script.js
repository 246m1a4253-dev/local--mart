const loginBtn = document.getElementById("loginBtn");

loginBtn.addEventListener("click", async () => {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const res = await fetch("/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username, password})
    });

    const data = await res.json();

    if(data.success){
        document.getElementById("auth-section").classList.add("hidden");
        document.getElementById("dashboard").classList.remove("hidden");
        loadItems("essentials");
    } else {
        document.getElementById("auth-msg").innerText = "Access Denied";
    }
});

async function loadItems(category){
    navigator.geolocation.getCurrentPosition(async position => {
        const res = await fetch(`/get-local-items?lat=${position.coords.latitude}&lon=${position.coords.longitude}&category=${category}`);
        const items = await res.json();

        const grid = document.getElementById("grid");
        grid.innerHTML = "";

        items.forEach(item => {
            grid.innerHTML += `
                <div class="item-card">
                    <h3>${item.name}</h3>
                    <p>${item.shop}</p>
                    <p>₹${item.price}</p>
                    ${item.nearest ? '<span class="badge">Nearest Shop</span>' : ''}
                </div>
            `;
        });
    });
}
