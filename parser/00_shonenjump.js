{
  // Go to https://www.shonenjump.com/j/ and run the following code in browser console

  const items = document.querySelectorAll("#series li");

  const results = Array.from(items)
    .slice(0, items.length / 2)
    .map((item) => ({
      name: item.querySelector("h3")?.textContent.trim() ?? "",
      author: item.querySelector("span")?.textContent.trim() ?? "",
      src: item.querySelector("img")?.src ?? "",
      href: item.querySelector("a")?.href ?? "",
    }));

  JSON.stringify(results);
  // Copy the results to data/00_ongoing.json
}

{
  // Go to https://www.shonenjump.com/j/rensai/archives/ and run the following code in browser console

  const merged = [];

  // Start: Run the following for each page
  const items = document.querySelector(".c-section ul").querySelectorAll("li");

  const results = Array.from(items).map((item) => ({
    name: item.querySelector("h3")?.textContent.trim() ?? "",
    author: item.querySelector("span")?.textContent.trim() ?? "",
    src: item.querySelector("img")?.src ?? "",
    href: item.querySelector("a")?.href ?? "",
  }));

  merged.push(...results);
  // End

  JSON.stringify(merged);
  // Copy the results to data/00_completed.json
}
