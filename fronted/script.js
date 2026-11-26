const grid = document.getElementById("product-grid");
const searchBox = document.getElementById("search-box");
let productList = [];

function discountPercent(product) {
  if (!product.originalPrice || product.originalPrice <= product.price) return 0;
  return Math.round(((product.originalPrice - product.price) / product.originalPrice) * 100);
}

function filterLocalProducts(category = "", search = "") {
  if (typeof DEFAULT_PRODUCTS === "undefined") return [];
  return DEFAULT_PRODUCTS.filter((product) => {
    const matchCategory = !category || product.category.toLowerCase() === category.toLowerCase();
    const matchSearch =
      !search ||
      product.name.toLowerCase().includes(search.toLowerCase()) ||
      product.brand.toLowerCase().includes(search.toLowerCase());
    return matchCategory && matchSearch;
  });
}

function renderProducts(items) {
  grid.innerHTML = "";

  if (!items || items.length === 0) {
    grid.innerHTML = "<p>No products found.</p>";
    return;
  }

  items.forEach((product) => {
    const wished = isWished(product._id);
    const off = discountPercent(product);

    grid.innerHTML += `
      <a class="card-link" href="product.html?id=${product._id}">
        <div class="card">
          <div class="card-img">
            <img src="${product.image}" alt="${product.name}" loading="lazy" />
            <button class="heart ${wished ? "active" : ""}" data-id="${product._id}">${wished ? "♥" : "♡"}</button>
          </div>
          <div class="card-info">
            <p class="brand">${product.brand}</p>
            <p class="name">${product.name}</p>
            <p class="price">
              Rs. ${product.price}
              ${off ? `<span class="old-price">Rs. ${product.originalPrice}</span><span class="off">(${off}% OFF)</span>` : ""}
            </p>
          </div>
        </div>
      </a>
    `;
  });
}

async function loadProducts(category = "", search = "") {
  let loaded = false;

  // Optimistic preview from local data to guarantee instant rendering
  const localItems = filterLocalProducts(category, search);
  if (localItems.length > 0) {
    productList = localItems;
    renderProducts(productList);
    loaded = true;
  }

  // Attempt to fetch fresh data from backend API
  try {
    const params = new URLSearchParams();
    if (category) params.append("category", category);
    if (search) params.append("search", search);

    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 4000);

    const response = await fetch(API_URL + "/api/products?" + params, {
      signal: controller.signal,
    });
    clearTimeout(timeoutId);

    if (response.ok) {
      const data = await response.json();
      if (Array.isArray(data) && data.length > 0) {
        productList = data;
        renderProducts(productList);
        loaded = true;
      }
    }
  } catch (err) {
    console.log("Using cached/local products catalog:", err.message);
  }

  if (!loaded) {
    renderProducts(filterLocalProducts(category, search));
  }
}

grid.addEventListener("click", (e) => {
  const btn = e.target.closest(".heart");
  if (!btn) return;

  e.preventDefault();
  e.stopPropagation();

  const product = productList.find((p) => String(p._id) === String(btn.dataset.id));
  if (!product) return;

  toggleWishlist(product);
  const wished = isWished(product._id);
  btn.textContent = wished ? "♥" : "♡";
  btn.classList.toggle("active", wished);
});

document.querySelectorAll(".menu li").forEach((item) => {
  item.addEventListener("click", () => {
    searchBox.value = "";
    loadProducts(item.dataset.category);
  });
});

searchBox.addEventListener("input", () => {
  loadProducts("", searchBox.value);
});

loadProducts();
