from datetime import datetime, timedelta

# Parent class
class Rental:
    intItem_Counter = 0

    def __init__(self, strItemID):
        self.strItemID = strItemID
        self.strStatus = "Available"
        Rental.intItem_Counter += 1

    # Encapsulation
    @property
    def strItemID(self):
        return self.__strItemID

    @strItemID.setter
    def strItemID(self, value):
        if value == "":
            raise Exception("Item ID cannot be empty")
        self.__strItemID = value

    # Encapsulation
    @property
    def strStatus(self):
        return self.__strStatus

    @strStatus.setter
    def strStatus(self, value):
        self.__strStatus = value

    def Mark_Rented(self):
        self.strStatus = "Rented"

    def Mark_Available(self):
        self.strStatus = "Available"

    # Abstraction
    def Calculate_Price(self, intHours):
        raise NotImplementedError("Subclass must implement this method")


# Inheritance
class Ski(Rental):
    intSki_Counter = 0

    def __init__(self, strItemID):
        super().__init__(strItemID)
        Ski.intSki_Counter += 1

    # Polymorphism
    def Calculate_Price(self, intHours):
        if intHours >= 168:
            return 200
        elif intHours >= 24:
            return 50
        else:
            return intHours * 15


# Inheritance
class Snowboard(Rental):
    intSnowboard_Counter = 0

    def __init__(self, strItemID):
        super().__init__(strItemID)
        Snowboard.intSnowboard_Counter += 1

    # Polymorphism
    def Calculate_Price(self, intHours):
        if intHours >= 168:
            return 160
        elif intHours >= 24:
            return 40
        else:
            return intHours * 10


class Customer:
    intCustomer_Counter = 0

    def __init__(self, strName, intCustomerID):
        self.strName = strName
        self.intCustomerID = intCustomerID
        self.rentalTime = None
        self.rentalBasis = 0
        self.lstItems = []
        Customer.intCustomer_Counter += 1

    # Encapsulation
    @property
    def strName(self):
        return self.__strName

    @strName.setter
    def strName(self, value):
        if value == "":
            raise Exception("Customer name cannot be empty")
        self.__strName = value

    # Encapsulation
    @property
    def intCustomerID(self):
        return self.__intCustomerID

    @intCustomerID.setter
    def intCustomerID(self, value):
        if value <= 0:
            raise Exception("Customer ID must be > 0")
        self.__intCustomerID = value

    # Customer makes rental request
    def Rent_Request(self, items, basis):
        self.lstItems = items
        self.rentalBasis = basis
        self.rentalTime = datetime.now()

    # Customer returns items 
    def Return_Request(self):
        if self.rentalTime and self.lstItems:
            return self.rentalTime, self.rentalBasis, self.lstItems
        else:
            return 0, 0, []


class RentalShop:
    intTotalRentals = 0
    dblTotalRevenue = 0

    def __init__(self):
        self.lstSkis = []
        self.lstSnowboards = []

    # Composition
    def Add_Ski(self, ski):
        self.lstSkis.append(ski)

    def Add_Snowboard(self, snowboard):
        self.lstSnowboards.append(snowboard)

    def Display_Inventory(self):
        print("\nAvailable Skis:")
        for ski in self.lstSkis:
            if ski.strStatus == "Available":
                print(ski.strItemID)

        print("\nAvailable Snowboards:")
        for sb in self.lstSnowboards:
            if sb.strStatus == "Available":
                print(sb.strItemID)

    # Polymorphism
    def Estimate_Rental(self, items, hours):
        total = 0
        for item in items:
            total += item.Calculate_Price(hours)
        return total

    def Apply_Family_Discount(self, total):
        return total * 0.75

    def Apply_Coupon(self, total, coupon):
        if coupon.upper().endswith("BBP"):
            return total * 0.90
        return total

    # Rent process
    def Rent_Items(self, customer, items):
        for item in items:
            if item.strStatus != "Available":
                raise Exception(f"{item.strItemID} not available")

            item.Mark_Rented()

        RentalShop.intTotalRentals += len(items)

    # Return process 
    def Return_Items(self, request, coupon=""):
        rentalTime, basis, items = request

        if rentalTime == 0:
            print("Invalid return request")
            return 0

        now = datetime.now()
        hours = (now - rentalTime).total_seconds() / 3600

        total = 0

        # Polymorphism
        for item in items:
            total += item.Calculate_Price(hours)
            item.Mark_Available()

        if 3 <= len(items) <= 5:
            total = self.Apply_Family_Discount(total)

        total = self.Apply_Coupon(total, coupon)

        RentalShop.dblTotalRevenue += total

        return total

    def Generate_Bill(self, customer, total):
        print("\n--- BILL ---")
        print("Customer:", customer.strName)
        print("ID:", customer.intCustomerID)
        print("Total: $", round(total, 2))

    @staticmethod
    def Display_Stats():
        print("\nTotal Rentals:", RentalShop.intTotalRentals)
        print("Total Revenue:", round(RentalShop.dblTotalRevenue, 2))


# =========================
# MAIN PROGRAM
# =========================
shop = RentalShop()

# Create inventory
for i in range(1, 6):
    shop.Add_Ski(Ski(f"S{i}"))

for i in range(1, 6):
    shop.Add_Snowboard(Snowboard(f"SB{i}"))

customer = Customer("John Doe", 101)

shop.Display_Inventory()

items = [shop.lstSkis[0], shop.lstSkis[1], shop.lstSnowboards[0]]

# Estimate
estimate = shop.Estimate_Rental(items, 5)
print("\nEstimated:", round(estimate, 2))

# Rent
customer.Rent_Request(items, 1)
shop.Rent_Items(customer, items)

# Simulate 5 hours
customer.rentalTime = datetime.now() - timedelta(hours=5)

# Return
request = customer.Return_Request()
total = shop.Return_Items(request, "SAVE10BBP")

# Bill
shop.Generate_Bill(customer, total)

RentalShop.Display_Stats()