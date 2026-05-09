console.log("AI Discovery Engine Started");

const cards = document.querySelectorAll(".card");

cards.forEach((card) => {

    card.addEventListener("mouseenter", () => {

        card.style.transform = "scale(1.03)";
        card.style.transition = "0.3s";

    });

    card.addEventListener("mouseleave", () => {

        card.style.transform = "scale(1)";

    });

});


const searchInput = document.querySelector(
    'input[name="query"]'
);

searchInput.addEventListener("focus", () => {

    searchInput.style.boxShadow =
        "0 0 20px rgba(59,130,246,0.6)";

});

searchInput.addEventListener("blur", () => {

    searchInput.style.boxShadow = "none";

});


function showLoader() {

    const button = document.querySelector("button");

    button.innerHTML = "Discovering...";

}

const form = document.querySelector("form");

form.addEventListener("submit", showLoader);