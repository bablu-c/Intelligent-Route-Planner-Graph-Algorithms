async function findRoute() {

    const source =
        document.getElementById("source").value;

    const destination =
        document.getElementById("destination").value;

    const objective =
        document.getElementById("objective").value;

    const response = await fetch(
        `http://127.0.0.1:8000/route?source=${source}&destination=${destination}&objective=${objective}`
    );

    const data = await response.json();

    document.getElementById("result").innerHTML =
        `
        <h3>Route</h3>
        <p>${data.route.join(" → ")}</p>

        <h3>Total Cost</h3>
        <p>${data.total_cost}</p>
        `;
}