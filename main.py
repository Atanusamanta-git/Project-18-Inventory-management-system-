class inventory:
    def __init__(self):
        self.products={}

    def add_product(self):
        name=input("Enter Product name: ")
        quantity=int(input("Enter Product Quantity: "))
        price=float(input("Enter Product Price: "))
        

        self.products[name]={"Quantity":quantity,"price":price}

        print("Product Added Succesfully!")
    def view_products(self):

        if len(self.products) == 0:
            print("Inventory is empty.")
            return

        print("\n--- Inventory ---")

        for name, details in self.products.items():
            print("Product:", name)
            print("Quantity:", details['Quantity'])
            print("Price:", details["price"])
            print("----------------")
    def update_product(self):
        name=input("Enter Product name: ")
        if name in self.products:
            quantity=int(input("Enter Product Quantity: "))
            self.products[name]["quantity"]=quantity
            print("Product Update Succesfully!")
        else:
            print("Product not found!!")
    def delete_product(self):
        name=input("Enter Product name: ")
        if name in self.products:
            del self.products[name]
            print("Product Delet Succesfully!")
        else:
            print("Product are not found!!")

#Creat object
invetry=inventory()

#main code
while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        invetry.add_product()

    elif choice == "2":
        invetry.view_products()

    elif choice == "3":
        invetry.update_product()

    elif choice == "4":
        invetry.delete_product()

    elif choice == "5":
        print("Close Inventory |=| Thank you!")
        break

    else:
        print("Invalid choice!!")

