class Product:
    def __init__(self, name: str, price: int, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity


class Shop:
    def __init__(self):
        self.data = {}
    
    def add_product(self, obj: object):
        if self.data.get(obj.name):
            self.data[obj.name].quantity += obj.quantity
            return
        self.data[obj.name] = obj

    def check_products(self):
        print("\nProducts:")
        for product in list(self.data.keys()):
            print(f"{product} | price: {self.data[product].price} | quantity: {self.data[product].quantity}")


class Cart:
    def __init__(self, shop: object):
        self.shop = shop
        self.products = []

    @staticmethod
    def deco(funk):
        def wrapper(*args, **kwargs):
            if args[0].shop.data.get(args[1]):
                return funk(*args, **kwargs)
            print("This product does not exist")
        return wrapper

    @deco
    def add_product(self, name: str):
        if self.shop.data.get(name).quantity > 0:
            self.products.append(name)
            self.shop.data.get(name).quantity -= 1
            return
        print("There is no such product in stock")

    @deco
    def del_product(self, name: str):
        if name in self.products:
            self.products.remove(name)
            self.shop.data.get(name).quantity += 1
            return
        print("You don't have such a product in your cart.")

    def check_cart(self):
        print("\nCart:")
        for product in self.products:
            print(product)

    def _total_amount(self):
        suma = 0
        for product in self.products:
            suma += self.shop.data[product].price
        return suma


class Order:
    @staticmethod
    def order(cart: object, discount: int):
        cost = cart._total_amount()

        if discount > 100:
            print("A discount greater than 100 percent is not possible.")
            discount = 100
        
        print("\n=====================")
        print("Tab:")
        print(f"cost of goods: {cost}")
        print("---------------------")    
        print(f"Discount: {discount}")
        print(f"For payment: {cost * (1 - 0.01 * discount)}")
        print("=====================\n")    
    


def main():
    shop = Shop()
    cart = Cart(shop)

    shop.add_product(Product("prod1", 100, 4))
    shop.add_product(Product("prod2", 10, 8))
    shop.add_product(Product("prod3", 50, 1))
    shop.add_product(Product("prod3", 50, 1))

    shop.check_products()

    cart.add_product("prod1")
    cart.add_product("prod1")
    cart.add_product("prod1")
    cart.add_product("prod3")
    cart.add_product("prod3")

    cart.del_product("prod2")

    cart.check_cart()

    Order.order(cart, 10)



if __name__ == "__main__":
    main()