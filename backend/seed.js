require("dotenv").config();
const mongoose = require("mongoose");
const Product = require("./models/Product");
const DEFAULT_PRODUCTS = require("./products-data");

const MONGO_URI = process.env.MONGO_URI;

if (!MONGO_URI) {
  console.log("Error: Please set MONGO_URI in your .env file before running seed.");
  process.exit(1);
}

mongoose
  .connect(MONGO_URI)
  .then(async () => {
    await Product.deleteMany();
    await Product.insertMany(DEFAULT_PRODUCTS);
    console.log(DEFAULT_PRODUCTS.length + " products successfully added to database!");
    process.exit(0);
  })
  .catch((err) => {
    console.log("Error seeding database:", err.message);
    process.exit(1);
  });
