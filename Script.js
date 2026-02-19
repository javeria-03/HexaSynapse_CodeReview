async function reviewCode() {

  const code = document.getElementById("code").value;
  const language = document.getElementById("language").value;
  const loading = document.getElementById("loading");
  const resultDiv = document.getElementById("result");

  if (!code.trim()) {
    alert("Please paste your code.");
    return;
  }

  loading.classList.remove("hidden");
  resultDiv.innerHTML = "";

  try {
    const response = await fetch("http://127.0.0.1:8000/review", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ code, language })
    });

    const data = await response.json();

    loading.classList.add("hidden");

    let scoreColor = "red";
    if (data.score >= 80) scoreColor = "green";
    else if (data.score >= 50) scoreColor = "orange";

    resultDiv.innerHTML = `
      <div class="bg-gray-800 p-6 rounded">
        <h2 class="text-xl font-bold mb-4">
          Final Score: 
          <span style="color:${scoreColor}">
            ${data.score}/100
          </span>
        </h2>

        <p><strong>Quality:</strong> ${data.quality}</p>
        <p><strong>Bugs:</strong> ${data.bugs}</p>
        <p><strong>Performance:</strong> ${data.performance}</p>
        <p><strong>Security:</strong> ${data.security}</p>
        <p><strong>Best Practices:</strong> ${data.best_practices}</p>

        <h3 class="mt-4 font-bold">Optimized Code:</h3>
        <pre class="bg-black p-3 mt-2 overflow-x-auto">
${data.optimized_code}
        </pre>
      </div>
    `;

  } catch (error) {
    loading.classList.add("hidden");
    resultDiv.innerHTML = "<p class='text-red-500'>Something went wrong.</p>";
  }
}
