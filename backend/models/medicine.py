
class Medicine:

    def __init__(self, medicine_id, name, category,
                 quantity, price, expiry_date):

        self.medicine_id = medicine_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price
        self.expiry_date = expiry_date

    def display_medicine(self):

        print("Medicine ID:", self.medicine_id)
        print("Medicine Name:", self.name)
        print("Category:", self.category)
        print("Available Quantity:", self.quantity)
        print("Price:", self.price)
        print("Expiry Date:", self.expiry_date)

    def to_dict(self):

        return {
            "medicine_id": self.medicine_id,
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "price": self.price,
            "expiry_date": self.expiry_date
        }
