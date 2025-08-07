
#Student NO : S4131740
#Name : Devendran Kannan
#Parts Attempted : I have fairly completed the Pass level, Credit Level, DI Level and HD Level

'''Approach: I have used classes and inheritance concepts which I learned in the class'''
'''Challenges: Implementing the HD Level is very tough, especially writing a data into a statas.txt file, and the reading the product CSV file is quite tough'''


# importing os package
import os

# importing datetime package
from datetime import datetime

# Creating class using class syntax
class Guest:
    def __init__(self, gid, name, rwrd, rwdrate=1.0, rdm_rate=0.01):
        self.gid = gid
        self.name = name
        self.rwdrate = rwdrate
        self.rwrd = rwrd
        self.rdm_rate = rdm_rate

    # getting rwrds
    def get_rwrd(self, total_cost):
        return round(total_cost * self.rwdrate)
    
    # updating rwrds
    def update_rwrd(self, value):
        self.rwrd += value

    # displaying info for class
    def display_info(self):
        print(f"Guest ID: {self.gid}, Name: {self.name}, rwrd: {self.rwrd}, "
              f"reward: {self.rwdrate}, Redeem Rate: {self.rdm_rate}")
    
    # setting reward
    def set_rwdrate(self, rate):
        self.rwdrate = rate
    
    #setting redeem rate
    def set_rdm_rate(self, rate):
        self.rdm_rate = rate


# Creating product class using product syntax
class Product:
    def __init__(self, prd_id, name, prc):
        self.prd_id = prd_id
        self.name = name
        self.prc = prc

    # displaying info products
    def display_info(self):
        pass


# Defining ApartmentUnit class
class ApartmentUnit(Product):
    def __init__(self, prd_id, name, prc, cpcity):
        super().__init__(prd_id, name, prc)
        self.cpcity = cpcity

    # displaying info for apartment unit
    def display_info(self):
        print(f"Apartment ID: {self.prd_id}, Name: {self.name}, prc: ${self.prc}, cpcity: {self.cpcity}")


# Creating SupplementaryItem class
class SupplementaryItem(Product):
    def __init__(self, prd_id, name, prc):
        super().__init__(prd_id, name, prc)

    def display_info(self):
        print(f"Supplementary Item ID: {self.prd_id}, Name: {self.name}, prc: ${self.prc}")


# Defining Bundle class for bundle products
class Bundle(Product):
    def __init__(self, bundle_id, name, prd_ids, prc):
        super().__init__(bundle_id, name, prc)
        self.prd_ids = prd_ids  # product ID included

    # displaying info for bundle products 
    def display_info(self):
        print(f"Bundle ID: {self.prd_id}, Name: {self.name}, prc: ${self.prc}, Products: {self.prd_ids}")
   
    # calculating prices
    def calculate_prc(self, products):
        total_prc = sum(product.prc for product in products)
        return 0.8 * total_prc


# Creating class Order
class Order:
    def __init__(self, guest, products, qnty, bkng_date, checkin_date, checkout_date):
        self.guest = guest
        self.products = products
        self.qnty = qnty
        self.bkng_date = bkng_date
        self.checkin_date = checkin_date
        self.checkout_date = checkout_date
    
    # computing cost
    def compute_cost(self):
        original_cost = sum(self.products[i].prc * self.qnty[i] for i in range(len(self.products)))
        discount = round(self.guest.rwrd * self.guest.rdm_rate)
        final_cost = max(original_cost - discount, 0)
        earned_rwrd = round(final_cost)
        return original_cost, discount, final_cost, earned_rwrd


# Creating class Records
class Records:
    def __init__(self):
        self.guests = []
        self.products = []
        self.order_list = []

    # reading orders
    def read_orders(self, filename):
        try:
            with open(filename, 'r') as file:
                for row in file:
                    line = row.strip().split(', ')
                    if len(line) < 4:
                        print("Invalid order line")
                        continue
                    guest_name = line[0].strip()
                    product_data = line[1:-3]
                    total_cost = float(line[-3])
                    earned_rwrds = int(line[-2])
                    order_date_time = line[-1]
                    orders = {"guest_name": guest_name,
                              "product_data": product_data,
                              "order_date_time": order_date_time,
                              "total_cost": total_cost,
                              "earned_rwrds": earned_rwrds}
                    self.order_list.append(orders)
            return self.order_list
        except FileNotFoundError as e:
            print(f"Error: {filename} not found. ", e)

    # displaying orders
    def display_orders(self):
        if not self.order_list:
            print("No orders found.")
            return

        print(f"{'Guest Name':<15}{'Products':<50}{'Total Cost':<12}{'Earned rwrds':<15}{'Order Date':<20}")
        print('-' * 120)

        for order in self.order_list:
            print(f"{order.get('guest_name', ''):<15}{str(order.get('product_data', '')):<50}{str(order.get('total_cost', '')):<12}{str(order.get('earned_rwrds', '')):<15}{str(order.get('order_date_time', '')):<20}")

    # reading guests
    def read_guests(self, filename):
        try:
            with open(filename, 'r') as file:
                for row in file:
                    row = row.strip()
                    if row:
                        gid, name, rwdrate, rwrd, rdm_rate = row.split(',')
                        guest = Guest(gid, name.strip(), int(rwrd), float(rwdrate), float(rdm_rate))
                        self.guests.append(guest)
        except FileNotFoundError:
            print(f"Error: {filename} not found.")

    # reading products
    def read_products(self, filename):
        try:
            with open(filename, 'r') as file:
                for row in file:
                    row = row.strip()
                    if row:
                        data = row.split(',')
                        prd_id = data[0].strip()
                        product_name = data[1].strip()
                        product_data = data[2:]

                        if prd_id.startswith('U'):
                            prc = float(product_data[0])
                            cpcity = int(product_data[1]) if len(product_data) > 1 else None
                            unit = ApartmentUnit(prd_id, product_name, prc, cpcity)
                            self.products.append(unit)

                        elif prd_id.startswith('SI'):
                            prc = float(product_data[0])
                            item = SupplementaryItem(prd_id, product_name, prc)
                            self.products.append(item)

                        elif prd_id.startswith('B'):
                            prd_ids = product_data[:-1]
                            prc = float(product_data[-1])
                            bundle = Bundle(prd_id, product_name, prd_ids, prc)
                            self.products.append(bundle)
        except FileNotFoundError:
            print(f"Error: {filename} not found.")

    # finding guests
    def find_guest(self, search_value):
        for guest in self.guests:
            if guest.gid == search_value or guest.name == search_value:
                return guest
        return None
    
    # finding products
    def find_product(self, search_value):
        for product in self.products:
            if product.prd_id == search_value or product.name == search_value:
                return product
        return None
   
    # listing guests
    def list_guests(self):
        for guest in self.guests:
            guest.display_info()

    # listing products
    def list_products(self, product_type=None):
        for product in self.products:
            if product_type == 'apartment' and isinstance(product, ApartmentUnit):
                product.display_info()
            elif product_type == 'supplementary' and isinstance(product, SupplementaryItem):
                product.display_info()
            elif product_type is None:
                product.display_info()

# creating class operations
class Operations:
    records = Records()

    guests_file = 'guests.csv' # Defining the file name for guests data from CSV file
    products_file = 'products.csv' # Defining the file name for products from CSV file
    orders_file = 'orders.csv'    # Defining the file name for orders from CSV file

    # Load guests from the specified CSV file into the system
    records.read_guests(guests_file)
    # Loading products from the CSV file into the system
    records.read_products(products_file)
    # Loading orders from the CSV file into the system
    records.read_orders(orders_file)

    @staticmethod
    # displaying menu
    def display_menu():
        while True:
            print("\n--- Main Menu ---")
            # making a booking
            print("1.  Make a booking")
            # displaying existing guests
            print("2.  Display existing guests")
            # displaying existing apartment units
            print("3.  Display existing apartment units")
            # displaying supplementary items
            print("4.  Display existing supplementary items")
            # adding/updating apartment unit
            print("5.  Add/update an apartment unit")
            # adding/updating supplementary item
            print("6.  Add/update a supplementary item")
            # adding/updating bundle
            print("7.  Add/update a bundle")
            # adjusting reward rates
            print("8.  Adjust reward of all guests")
            # adjusting redeem rates
            print("9.  Adjust redeem rate of all guests")
            # displaying all orders
            print("10. Display all orders")
            # generate key statistics
            print("11  Generate key statistics")
            # displaying guest order history
            print("12  Displaying guest order history")
            # exiting the program
            print("13  Exit the program")
            choice = input("Choose an option: ")

            if choice == '1':
                Operations.make_booking(Operations.records)
            elif choice == '2':
                Operations.records.list_guests()
            elif choice == '3':
                Operations.records.list_products('apartment')
            elif choice == '4':
                Operations.records.list_products('supplementary')
            elif choice == '5':
                Operations.add_update_apartment(Operations.records)
            elif choice == '6':
                Operations.add_update_supplementary(Operations.records)
            elif choice == '7':
                Operations.add_update_bundle(Operations.records)
            elif choice == '8':
                Operations.adjust_rwdrate(Operations.records)
            elif choice == '9':
                Operations.adjust_rdm_rate(Operations.records)
            elif choice == '10':
                Operations.records.display_orders()
            elif choice == '11':
                print("Generate Key Statistics")
            elif choice == '12':
                print("Displaying guest order history")
            elif choice == '13':
                print("Exit the program")    
                break
            else:
                print("Enter valid option. Please try again.")

    @staticmethod
    # making booking
    def make_booking(records):
        try:
            # entering guest name
            guest_name = input("enter the name of the guest: ")
            if not guest_name.isalpha():
                raise ValueError("Guest name has to be in alphabetic characters.")
            guest = records.find_guest(guest_name)
            if not guest:
                print("Guest not found. Adding new guest.")
                gid = input("please enter the guest ID: ")
                rwrd = int(input("Please Enter initial rwrd points: "))
                guest = Guest(gid, guest_name, rwrd)
                records.guests.append(guest)

            # entering product ID
            prd_id = input("type the Apartment ID: ")
            product = records.find_product(prd_id)
            if not product:
                raise ValueError("Invalid Apartment ID.")
            
            # if instance bundle 
            if isinstance(product, Bundle):
                print(f"Bundle {product.name} selected. It contains the following items:")
                products = []
                qnty = []
                for prd_id in product.prd_ids:
                    bundle_product = records.find_product(prd_id)
                    if bundle_product:
                        products.append(bundle_product)
                        qnty.append(1)
                        print(f"{bundle_product.name}")
                prc = product.calculate_prc(products)
                print(f"Total Bundle prc (after 20% discount): ${prc}")
            else:
                # entering number of guests
                num_guests = int(input("Enter the total no of guests: "))
                if num_guests <= 0 or num_guests > product.cpcity:
                    raise ValueError("Invalid number of guests. Must be within apartment cpcity.")
                # entering check in date
                checkin_date = input("check-in date (YYYY-MM-DD): ")
                # entering check out date
                checkout_date = input("check-out date (YYYY-MM-DD): ")
                checkin_date = datetime.strptime(checkin_date, '%Y-%m-%d')
                checkout_date = datetime.strptime(checkout_date, '%Y-%m-%d')
                if checkout_date <= checkin_date:
                    raise ValueError("Check-out date must be after check-in date.")
               
                # calculating length od stays
                nights = (checkout_date - checkin_date).days
                products = [product]
                qnty = [nights]

            bkng_date = datetime.now()
            order = Order(guest, products, qnty, bkng_date, checkin_date, checkout_date)
            original_cost, discount, final_cost, earned_rwrd = order.compute_cost()
            orders = {"guest_name": guest.name,
                      "product_data": [product.name for product in products],
                      "order_date_time": bkng_date,
                      "total_cost": final_cost,
                      "earned_rwrds": earned_rwrd}

            guest.update_rwrd(earned_rwrd)

            print(f"Guest: {guest.name}, Products: {[product.name for product in products]}, qnty: {qnty}, Booking Date: {bkng_date}")
            records.order_list.append(orders)

            print("=========================================================")
            print(f"Guest name: {guest.name}")
            print(f"Booking date: {bkng_date.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Total cost: $ {original_cost} (AUD)")
            print(f"Discount based on points: $ {discount} (AUD)")
            print(f"Final total cost: $ {final_cost} (AUD)")
            print(f"Earned rwrds: {earned_rwrd} (points)")
            print("Thank you for your booking!")
            print("=========================================================")

            print("\n--- Current Orders ---")
            records.display_orders()

        except ValueError as e:
            print(f"Error: {e}")
            print("Booking not completed. Please try again.")

    @staticmethod
    # adding or updating apartment
    def add_update_apartment(records):
        try:
            # entering the apartment id
            apt_id = input("Enter Apartment ID to add or update: ")
            # entering the apartment name
            apt_name = input("Enter Apartment Name: ")
            # entering price per night
            apt_prc = float(input("Enter prc per Night: "))
            # entering capacity
            apt_cpcity = int(input("Enter cpcity: "))

            # finding the existing apartment
            existing_apartment = records.find_product(apt_id)
            if existing_apartment and isinstance(existing_apartment, ApartmentUnit):
                # existing apartment name
                existing_apartment.name = apt_name
                # existing apartment price
                existing_apartment.prc = apt_prc
                # existing apartment capacity
                existing_apartment.cpcity = apt_cpcity
                print(f"Apartment {apt_id} updated successfully!")
            else:
                new_apartment = ApartmentUnit(apt_id, apt_name, apt_prc, apt_cpcity)
                records.products.append(new_apartment)
                print(f"Apartment {apt_id} added successfully!")
        # except value error
        except ValueError as e:
            print(f"Error: {e}")
            # cannot add/update apartment
            print("Could not add/update apartment.")

    @staticmethod
    # adding or updating supplementary item
    def add_update_supplementary(records):
        try:
            # enetering supplementary ID or adding or updating
            supp_id = input("Enter Supplementary Item ID to add or update: ")
            # entering supplementary item name
            supp_name = input("Enter Supplementary Item Name: ")
            # entering price
            supp_prc = float(input("Enter prc: "))

            existing_item = records.find_product(supp_id)
            if existing_item and isinstance(existing_item, SupplementaryItem):
                existing_item.name = supp_name
                existing_item.prc = supp_prc
                # supplementary item updated successfully
                print(f"Supplementary Item {supp_id} updated successfully!")
            else:
                new_item = SupplementaryItem(supp_id, supp_name, supp_prc)
                records.products.append(new_item)
                print(f"Supplementary Item {supp_id} added successfully!")
        # except value error
        except ValueError as e:
            print(f"Error: {e}")
            # cannot add/update supplementary item
            print("Could not add/update supplementary item.")

    @staticmethod
    # adding or updating bundles
    def add_update_bundle(records):
        try:
            # entering bundle ID
            bundle_id = input("Enter Bundle ID to add or update: ")
            # entering bundle name
            bundle_name = input("Enter Bundle Name: ")
            bundle_products = []
            while True:
                prd_id = input("Enter Product ID to include in the bundle (or 'done' to finish): ")
                if prd_id.lower() == 'done':
                    break
                product = records.find_product(prd_id)
                if product:
                    bundle_products.append(product)
                else:
                    print("Invalid product ID.")

            bundle_prc = float(input("Enter Total Bundle prc: "))
            existing_bundle = records.find_product(bundle_id)
            if existing_bundle and isinstance(existing_bundle, Bundle):
                existing_bundle.name = bundle_name
                existing_bundle.prc = bundle_prc
                existing_bundle.products = bundle_products
                print(f"Bundle {bundle_id} updated successfully!")
            else:
                new_bundle = Bundle(bundle_id, bundle_name, bundle_products, bundle_prc)
                records.products.append(new_bundle)
                print(f"Bundle {bundle_id} added successfully!")
        # excepting value error
        except ValueError as e:
            print(f"Error: {e}")
            # could not update add/update bundle
            print("Could not add/update bundle.")

    @staticmethod
    # adjusting rewards
    def adjust_rwdrate(records):
        try:
            # entering reward rate for all guests
            new_rate = float(input("Enter new reward for all guests (e.g., 1.0 for 100%): "))
            if new_rate <= 0:
                # reward must be positive integer
                raise ValueError("reward must be a positive number.")
            for guest in records.guests:
                guest.set_rwdrate(new_rate)
                # reward rate updating
            print(f"reward updated to {new_rate} for all guests.")
            # except value error
        except ValueError as e:
            print(f"Error: {e}")
            print("Invalid input for reward.")

    @staticmethod
    # adjusting redeem rates
    def adjust_rdm_rate(records):
        try:
            # entering redeem rates
            new_rate = float(input("Enter new redeem rate for all guests (e.g., 0.01 for 1%): "))
            if new_rate < 0.01:
                # redeem rate must be atleast 1%
                raise ValueError("Redeem rate must be at least 1%.")
            for guest in records.guests:
                guest.set_rdm_rate(new_rate)
                # redeem rate is updating
            print(f"Redeem rate updated to {new_rate} for all guests.")
            # excepting value error
        except ValueError as e:
            print(f"Error: {e}")
            print("Invalid input for redeem rate.")

# operations 
if __name__ == "__main__":
    operation = Operations()
    operation.display_menu()