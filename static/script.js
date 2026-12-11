
const newsContainer = document.getElementById("newsContainer");
const searchInput = document.getElementById("searchInput");
const categoryButtons = document.querySelectorAll("#categories button");

// Get article cards loaded by Flask from SQLite
const newsCards = Array.from(
    newsContainer.querySelectorAll(".news-card")
);

let selectedCategory = "all";

// Filter news
function filterNews() {

    const searchText = searchInput.value.toLowerCase();

    newsCards.forEach(function(card) {

        const category = card.dataset.category.toLowerCase();
        const articleText = card.textContent.toLowerCase();

        const matchesCategory =
            selectedCategory === "all" ||
            category === selectedCategory;

        const matchesSearch =
            articleText.includes(searchText);

        if (matchesCategory && matchesSearch) {
            card.style.display = "";
        } else {
            card.style.display = "none";
        }

    });

}

// Search event
searchInput.addEventListener("input", filterNews);

// Category button events
categoryButtons.forEach(function(button) {

    button.addEventListener("click", function() {

        selectedCategory = button.textContent.trim().toLowerCase();

        categoryButtons.forEach(function(btn) {
            btn.classList.remove("active");
        });

        button.classList.add("active");

        filterNews();

    });

});
