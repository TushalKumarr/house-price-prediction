const form = document.getElementById("house-form");
const result = document.getElementById("result");

form.addEventListener("submit", async function (event) {
  // Stop the page from reloading
  event.preventDefault();

  // Collect all form values into one object
  const house = Object.fromEntries(new FormData(form));

  result.textContent = "Predicting...";

  try {
    // Send the values to Flask
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(house)
    });

    if (!response.ok) {
      throw new Error("Server error");
    }

    // Show the price that Flask sends back
    const data = await response.json();
    result.textContent = "Estimated price: " + data.price.toLocaleString("en-US");
  } catch (error) {
    result.textContent = "Something went wrong. Check that app.py is running.";
  }
});
