// ==========================================================================
// MYNTRA CLONE - BOOTSTRAP 5 APPLICATION CONTROLLER
// ==========================================================================

const PRODUCTS_DATA = [
  {
    id: "prod-1",
    brand: "Nike",
    name: "Air Zoom Pegasus Running Shoes",
    price: 3499,
    originalPrice: 6995,
    category: "Footwear",
    gender: "Men",
    rating: "4.4",
    reviews: "1.8k",
    image: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-2",
    brand: "H&M",
    name: "Relaxed Fit Pure Cotton T-Shirt",
    price: 799,
    originalPrice: 1299,
    category: "Men",
    gender: "Men",
    rating: "4.2",
    reviews: "950",
    image: "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-3",
    brand: "Puma",
    name: "Classic Colorblocked Track Jacket",
    price: 2999,
    originalPrice: 5999,
    category: "Men",
    gender: "Men",
    rating: "4.5",
    reviews: "620",
    image: "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-4",
    brand: "Levis",
    name: "511 Slim Fit Stretch Denim Jeans",
    price: 1799,
    originalPrice: 3599,
    category: "Men",
    gender: "Men",
    rating: "4.6",
    reviews: "2.4k",
    image: "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-5",
    brand: "Roadster",
    name: "Men Casual Cotton Checked Shirt",
    price: 699,
    originalPrice: 1599,
    category: "Men",
    gender: "Men",
    rating: "4.1",
    reviews: "3.1k",
    image: "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-6",
    brand: "Wrogn",
    name: "Printed Fleece Hooded Sweatshirt",
    price: 1299,
    originalPrice: 2599,
    category: "Men",
    gender: "Men",
    rating: "4.3",
    reviews: "880",
    image: "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-7",
    brand: "US Polo",
    name: "Embroidered Pique Slim Fit Polo",
    price: 999,
    originalPrice: 1999,
    category: "Men",
    gender: "Men",
    rating: "4.5",
    reviews: "1.2k",
    image: "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-8",
    brand: "Campus",
    name: "Street Retro Chunky Casual Sneakers",
    price: 1499,
    originalPrice: 2999,
    category: "Footwear",
    gender: "Men",
    rating: "4.2",
    reviews: "540",
    image: "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-9",
    brand: "Zara",
    name: "Floral Print Summer Maxi Wrap Dress",
    price: 2599,
    originalPrice: 4299,
    category: "Women",
    gender: "Women",
    rating: "4.7",
    reviews: "1.4k",
    image: "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-10",
    brand: "Biba",
    name: "Embroidered Cotton Straight Kurta",
    price: 1299,
    originalPrice: 2599,
    category: "Women",
    gender: "Women",
    rating: "4.4",
    reviews: "2.1k",
    image: "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-11",
    brand: "W",
    name: "Festive Embroidered Anarkali Kurta Set",
    price: 2199,
    originalPrice: 4399,
    category: "Women",
    gender: "Women",
    rating: "4.6",
    reviews: "790",
    image: "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-12",
    brand: "Libas",
    name: "Printed Flared Kurti With Palazzo",
    price: 1499,
    originalPrice: 2999,
    category: "Women",
    gender: "Women",
    rating: "4.3",
    reviews: "1.6k",
    image: "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-13",
    brand: "Vero Moda",
    name: "Oversized Trucker Denim Jacket",
    price: 1999,
    originalPrice: 3999,
    category: "Women",
    gender: "Women",
    rating: "4.5",
    reviews: "450",
    image: "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-14",
    brand: "Mango",
    name: "Ribbed Knit Chic Summer Crop Top",
    price: 899,
    originalPrice: 1799,
    category: "Women",
    gender: "Women",
    rating: "4.2",
    reviews: "820",
    image: "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-15",
    brand: "Aurelia",
    name: "Floral Daily Wear Cotton Kurti",
    price: 799,
    originalPrice: 1599,
    category: "Women",
    gender: "Women",
    rating: "4.3",
    reviews: "1.9k",
    image: "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-16",
    brand: "Steve Madden",
    name: "Ankle Strap Party Block Heels",
    price: 2799,
    originalPrice: 4999,
    category: "Footwear",
    gender: "Women",
    rating: "4.6",
    reviews: "320",
    image: "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-17",
    brand: "Adidas",
    name: "Kids Unisex Lightweight Running Shoes",
    price: 1999,
    originalPrice: 3299,
    category: "Footwear",
    gender: "Kids",
    rating: "4.6",
    reviews: "410",
    image: "https://images.unsplash.com/photo-1514989940723-e8e51635b782?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-18",
    brand: "Gini & Jony",
    name: "Boys Pack of 2 Pure Cotton T-Shirts",
    price: 699,
    originalPrice: 1399,
    category: "Kids",
    gender: "Kids",
    rating: "4.3",
    reviews: "680",
    image: "https://images.unsplash.com/photo-1622290291468-a28f7a7dc6a8?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-19",
    brand: "Max",
    name: "Girls Floral Embellished Party Frock",
    price: 1199,
    originalPrice: 2399,
    category: "Kids",
    gender: "Kids",
    rating: "4.5",
    reviews: "530",
    image: "https://images.unsplash.com/photo-1607522370275-f14206abe5d3?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-20",
    brand: "Allen Solly",
    name: "Boys Striped Cotton Collar Polo",
    price: 599,
    originalPrice: 1199,
    category: "Kids",
    gender: "Kids",
    rating: "4.4",
    reviews: "720",
    image: "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-21",
    brand: "Puma",
    name: "Kids Soft Elasticated Track Pants",
    price: 899,
    originalPrice: 1799,
    category: "Kids",
    gender: "Kids",
    rating: "4.4",
    reviews: "390",
    image: "https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-22",
    brand: "H&M",
    name: "Kids Light Wash Denim Bermudas",
    price: 549,
    originalPrice: 1099,
    category: "Kids",
    gender: "Kids",
    rating: "4.1",
    reviews: "440",
    image: "https://images.unsplash.com/photo-1519457431-44ccd64a579b?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-23",
    brand: "Fabindia",
    name: "Kids Silk Blend Ethnic Kurta Set",
    price: 1099,
    originalPrice: 1999,
    category: "Kids",
    gender: "Kids",
    rating: "4.7",
    reviews: "310",
    image: "https://images.unsplash.com/photo-1596870230751-ebdfce98ec42?w=600&auto=format&fit=crop&q=80",
  },
  {
    id: "prod-24",
    brand: "Crocs",
    name: "Kids Classic Waterproof Clogs",
    price: 1299,
    originalPrice: 2199,
    category: "Footwear",
    gender: "Kids",
    rating: "4.8",
    reviews: "1.1k",
    image: "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600&auto=format&fit=crop&q=80",
  },
];

// State Storage Helpers
function getWishlist() {
  return JSON.parse(localStorage.getItem("myntra_wishlist")) || [];
}

function saveWishlist(list) {
  localStorage.setItem("myntra_wishlist", JSON.stringify(list));
  updateBadges();
}

function getBag() {
  return JSON.parse(localStorage.getItem("myntra_bag")) || [];
}

function saveBag(bag) {
  localStorage.setItem("myntra_bag", JSON.stringify(bag));
  updateBadges();
}

function updateBadges() {
  const wishBadge = document.getElementById("wishlistCountBadge");
  const bagBadge = document.getElementById("bagCountBadge");

  if (wishBadge) wishBadge.textContent = getWishlist().length;
  if (bagBadge) {
    const totalQty = getBag().reduce((sum, item) => sum + item.qty, 0);
    bagBadge.textContent = totalQty;
  }
}

// Show Toast Notification
function showToast(message) {
  const toastEl = document.getElementById("cartToast");
  const toastMsg = document.getElementById("toastMessage");
  if (toastEl && toastMsg) {
    toastMsg.textContent = message;
    const toast = new bootstrap.Toast(toastEl, { delay: 3000 });
    toast.show();
  }
}

// Discount Calculation
function calcDiscount(orig, curr) {
  if (!orig || orig <= curr) return 0;
  return Math.round(((orig - curr) / orig) * 100);
}

// Render Products Grid
let currentCategory = "all";
let currentSearch = "";
let selectedProductForModal = null;
let chosenModalSize = "S";

function renderProducts() {
  const grid = document.getElementById("productsGrid");
  const countEl = document.getElementById("resultsCount");
  if (!grid) return;

  const wishlist = getWishlist();

  const filtered = PRODUCTS_DATA.filter((p) => {
    const matchCat =
      currentCategory === "all" ||
      p.category.toLowerCase() === currentCategory.toLowerCase() ||
      p.gender.toLowerCase() === currentCategory.toLowerCase();
    const matchSearch =
      !currentSearch ||
      p.name.toLowerCase().includes(currentSearch.toLowerCase()) ||
      p.brand.toLowerCase().includes(currentSearch.toLowerCase());
    return matchCat && matchSearch;
  });

  if (countEl) {
    countEl.textContent = `Showing ${filtered.length} products found`;
  }

  if (filtered.length === 0) {
    grid.innerHTML = `
      <div class="col-12 text-center py-5">
        <i class="bi bi-search text-muted fs-1 mb-3"></i>
        <h5 class="fw-bold">No products found matching your search</h5>
        <p class="text-muted">Try checking your spelling or clearing filters</p>
        <button class="btn btn-outline-danger btn-sm mt-2" onclick="resetFilters()">Reset All Filters</button>
      </div>
    `;
    return;
  }

  grid.innerHTML = filtered
    .map((product) => {
      const isWished = wishlist.includes(product.id);
      const discount = calcDiscount(product.originalPrice, product.price);

      return `
        <div class="col-6 col-md-4 col-lg-3 product-item">
          <div class="product-card h-100">
            <div class="product-img-wrapper">
              <a href="product.html?id=${product.id}">
                <img src="${product.image}" alt="${product.name}" loading="lazy" />
              </a>
              <button class="wishlist-btn ${isWished ? "active" : ""}" data-id="${product.id}" title="Wishlist">
                <i class="bi ${isWished ? "bi-heart-fill text-danger" : "bi-heart"}"></i>
              </button>
              <div class="rating-badge">
                <span>${product.rating}</span>
                <i class="bi bi-star-fill text-success" style="font-size: 0.65rem;"></i>
                <span class="text-muted ms-1">| ${product.reviews}</span>
              </div>
            </div>
            <div class="card-details d-flex flex-column justify-content-between">
              <div>
                <h6 class="brand-name">${product.brand}</h6>
                <p class="product-title">${product.name}</p>
                <div class="price-row">
                  <span class="current-price">Rs. ${product.price}</span>
                  <span class="mrp-price">Rs. ${product.originalPrice}</span>
                  <span class="discount-tag">(${discount}% OFF)</span>
                </div>
              </div>
              <button class="quick-add-btn mt-2" onclick="openSizeModal('${product.id}')">
                <i class="bi bi-bag-plus me-1"></i> ADD TO BAG
              </button>
            </div>
          </div>
        </div>
      `;
    })
    .join("");
}

// Reset Filters
function resetFilters() {
  currentCategory = "all";
  currentSearch = "";
  const sInput = document.getElementById("searchInput");
  if (sInput) sInput.value = "";
  document.querySelectorAll(".filter-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.filter === "all");
  });
  renderProducts();
}

// Quick Size Modal Handler
function openSizeModal(productId) {
  const product = PRODUCTS_DATA.find((p) => p.id === productId);
  if (!product) return;

  selectedProductForModal = product;
  chosenModalSize = "S";

  document.getElementById("modalProductImg").src = product.image;
  document.getElementById("modalProductBrand").textContent = product.brand;
  document.getElementById("modalProductName").textContent = product.name;
  document.getElementById("modalProductPrice").textContent = `Rs. ${product.price}`;

  // Reset size choice buttons
  document.querySelectorAll(".size-choice-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.size === "S");
  });

  const sizeModal = new bootstrap.Modal(document.getElementById("sizeModal"));
  sizeModal.show();
}

// Event Listeners Initialization
document.addEventListener("DOMContentLoaded", () => {
  updateBadges();
  renderProducts();

  // Search input handler
  const searchInput = document.getElementById("searchInput");
  if (searchInput) {
    searchInput.addEventListener("input", (e) => {
      currentSearch = e.target.value.trim();
      renderProducts();
    });
  }

  // Filter pills handler
  const filterPills = document.querySelectorAll(".filter-btn");
  filterPills.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterPills.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      currentCategory = btn.dataset.filter;
      renderProducts();
    });
  });

  // Nav category links handler
  const navCategories = document.querySelectorAll(".category-nav");
  navCategories.forEach((link) => {
    link.addEventListener("click", (e) => {
      e.preventDefault();
      const cat = link.dataset.category;
      currentCategory = cat;
      filterPills.forEach((b) => {
        b.classList.toggle("active", b.dataset.filter === cat);
      });
      renderProducts();
      document.getElementById("catalog").scrollIntoView({ behavior: "smooth" });
    });
  });

  // Wishlist toggle listener on grid
  const grid = document.getElementById("productsGrid");
  if (grid) {
    grid.addEventListener("click", (e) => {
      const wishBtn = e.target.closest(".wishlist-btn");
      if (!wishBtn) return;

      e.preventDefault();
      const id = wishBtn.dataset.id;
      let wishlist = getWishlist();

      if (wishlist.includes(id)) {
        wishlist = wishlist.filter((item) => item !== id);
        showToast("Removed from Wishlist");
      } else {
        wishlist.push(id);
        showToast("Added to your Wishlist!");
      }

      saveWishlist(wishlist);
      renderProducts();
    });
  }

  // Modal size selector buttons
  const modalSizesContainer = document.getElementById("modalSizesContainer");
  if (modalSizesContainer) {
    modalSizesContainer.addEventListener("click", (e) => {
      const btn = e.target.closest(".size-choice-btn");
      if (!btn) return;

      document.querySelectorAll(".size-choice-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      chosenModalSize = btn.dataset.size;
    });
  }

  // Confirm Add to Bag in Modal
  const confirmBtn = document.getElementById("confirmAddToCartBtn");
  if (confirmBtn) {
    confirmBtn.addEventListener("click", () => {
      if (!selectedProductForModal) return;

      const bag = getBag();
      const itemKey = `${selectedProductForModal.id}|${chosenModalSize}`;
      const existing = bag.find((item) => item.key === itemKey);

      if (existing) {
        existing.qty += 1;
      } else {
        bag.push({
          key: itemKey,
          id: selectedProductForModal.id,
          brand: selectedProductForModal.brand,
          name: selectedProductForModal.name,
          price: selectedProductForModal.price,
          originalPrice: selectedProductForModal.originalPrice,
          image: selectedProductForModal.image,
          size: chosenModalSize,
          qty: 1,
        });
      }

      saveBag(bag);
      showToast(`${selectedProductForModal.brand} (Size ${chosenModalSize}) added to Bag!`);

      const modalEl = document.getElementById("sizeModal");
      const modalInstance = bootstrap.Modal.getInstance(modalEl);
      if (modalInstance) modalInstance.hide();
    });
  }
});
