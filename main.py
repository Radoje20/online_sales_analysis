from product import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("Gaming Laptop", 1200, 3)
p2 = Product("Wireless Mouse", 25, 40)
p3 = Product("Mechanical Keyboard", 80, 15)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)