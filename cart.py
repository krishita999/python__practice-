class Cart:
    def __init__(self):
        self.items = []
    def add(self,item):
        self.items.append(item)
    def remove(self,item):
        if item in self.items:
            self.items.remove(item)
        else:
            print(f"Item {item} is not in the cart")

    def list_items(self):
        return self.items
    def __len__(self):
        return len(self.items)
    def __getitem__(self,index):
        return self.items[index]
    def __contains__(self,item):
        return item in self.items
    def __iter__(self):
        return iter(self.items)

cart = Cart()
cart.add("Icecream")
cart.add("Laptop")
print(cart.list_items())
cart.remove("Icecream")
print(cart.list_items())
print(cart.__len__())
print(cart.__iter__())
print("Laptop" in cart)





