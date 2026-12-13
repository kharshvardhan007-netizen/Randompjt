// Get all filter buttons
const filterButtons = document.querySelectorAll(".filter-btn");

// Get all portfolio cards
const portfolioItems = document.querySelectorAll(".portfolio-item");

// Add click event to each filter button
filterButtons.forEach(button => {

    button.addEventListener("click", () => {

        // Remove active class from all buttons
        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        // Add active class to clicked button
        button.classList.add("active");

        // Get selected category
        const filter = button.dataset.filter;

        // Filter the portfolio cards
        portfolioItems.forEach(item => {

            const category = item.dataset.category;

            if (filter === "all" || filter === category) {
                item.classList.remove("hidden");
            } else {
                item.classList.add("hidden");
            }

        });

    });

});