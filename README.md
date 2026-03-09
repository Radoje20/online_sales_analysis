# Online Sales Analysis

## Project Description
This project is a Python program for managing products and a shopping cart in an online store. It demonstrates Object-Oriented Programming (OOP) concepts and Git version control.

## Classes

### Product
- Attributes: `name`, `price`, `quantity`
- Methods:
  - `display_info()` – shows product information
  - `update_quantity()` – updates product quantity

### ProductManager
- Attributes: list of all products
- Methods:
  - `add_product()` – add a new product
  - `remove_product()` – remove a product by name
  - `display_products()` – show all products
  - `total_inventory_value()` – calculate total value of all products

### Cart
- Attributes: `cart_items` – list of products in cart
- Methods:
  - `add_to_cart()` – add product to cart
  - `show_cart()` – display products in cart
  - `total_price()` – calculate total price of cart

## Functionality
- Create products and add them to the manager
- Add products to the shopping cart
- Display cart contents and total price
- All sensitive data like `config.json` is ignored in Git

## GitHub & Version Control
- Project uses branches, merges, and resolves conflicts
- `.gitignore` ensures sensitive files and cache are not uploaded