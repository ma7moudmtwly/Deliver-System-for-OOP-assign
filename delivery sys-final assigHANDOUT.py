#classes:




class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return str(self.BuildingNumber) + " " + self.Street + ", " + self.City


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.__TrackingCode = tracking_code
        self.__Description = "No Description"
        self.__Weight = 1
        self.__DeliveryFee = 1
        self.__Destination = "Unknown"

        self.Description = description
        self.Weight = weight
        if delivery_fee > 0:
            self.__DeliveryFee = delivery_fee
        else:
            print("Invalid delivery fee! Must be greater than 0.")
        self.Destination = destination
        self.DeliveryAddress = delivery_address

    @property
    def TrackingCode(self):
        return self.__TrackingCode

    @property
    def Description(self):
        return self.__Description

    @Description.setter
    def Description(self, value):
        if value != None and value.strip() != "":
            self.__Description = value
        else:
            print("Invalid description! Cannot be empty or whitespace.")

    @property
    def Weight(self):
        return self.__Weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__Weight = value
        else:
            print("Invalid weight! Must be greater than 0.")

    @property
    def DeliveryFee(self):
        return self.__DeliveryFee

    @property
    def Destination(self):
        return self.__Destination

    @Destination.setter
    def Destination(self, value):
        if value != None and value.strip() != "":
            self.__Destination = value
        else:
            print("Invalid destination! Cannot be empty or whitespace.")

    @property
    def EstimatedCost(self):
        return self.__DeliveryFee + (self.__Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__DeliveryFee = new_fee
        else:
            print("Invalid delivery fee! Must be greater than 0.")

    def PrintBasicInfo(self):
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight, "KG")
        print("Delivery Fee  :", self.DeliveryFee, "EGP")
        print("Destination   :", self.Destination)
        if self.DeliveryAddress != None:
            print("Address       :", self.DeliveryAddress.GetFullAddress())

    def PrintShipment(self):
        self.PrintBasicInfo()
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)

    def PrintShipment(self):
        print("Standard Shipment")
        print()
        self.PrintBasicInfo()
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.__ExtraFee = 0
        self.ExtraFee = extra_fee

    @property
    def ExtraFee(self):
        return self.__ExtraFee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value >= 0:
            self.__ExtraFee = value
        else:
            print("Invalid extra fee! Must be 0 or greater.")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.__ExtraFee

    def PrintShipment(self):
        print("Express Shipment")
        print()
        self.PrintBasicInfo()
        print("Extra Fee     :", self.ExtraFee, "EGP")
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.__DestinationCountry = "Unknown"
        self.__CustomsFee = 0
        self.DestinationCountry = destination_country
        self.CustomsFee = customs_fee

    @property
    def DestinationCountry(self):
        return self.__DestinationCountry

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value != None and value.strip() != "":
            self.__DestinationCountry = value
        else:
            print("Invalid destination country! Cannot be empty or whitespace.")

    @property
    def CustomsFee(self):
        return self.__CustomsFee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value >= 0:
            self.__CustomsFee = value
        else:
            print("Invalid customs fee! Must be 0 or greater.")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.__CustomsFee

    def PrintShipment(self):
        print("International Shipment")
        print()
        self.PrintBasicInfo()
        print("Destination Country:", self.DestinationCountry)
        print("Customs Fee        :", self.CustomsFee, "EGP")
        print("Estimated Cost     :", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self, center_name=""):
        self.CenterName = center_name
        self.__shipments = [None] * 20

    def indexer(self, index, new_shipment=None):
        if new_shipment == None:
            if index >= 0 and index < 20:
                return self.__shipments[index]
            else:
                return None
        else:
            if index >= 0 and index < 20:
                self.__shipments[index] = new_shipment

    def AddShipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] == None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, tracking_code):
        for i in range(20):
            if self.__shipments[i] != None and self.__shipments[i].TrackingCode == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        print()
        print("========================================")
        print("Delivery Center :", self.CenterName)
        print("========================================")
        for i in range(20):
            if self.__shipments[i] != None:
                self.__shipments[i].PrintShipment()
                print("----------------------------------------")


def read_address():
    city = input("City: ")
    street = input("Street: ")
    building = int(input("Building Number: "))
    return DeliveryAddress(city, street, building)


#main




def main():
    
    center_name = input("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    #
    print()
    print("--- Enter Standard Shipment Data ---")
    s_code = input("Tracking Code: ")
    s_desc = input("Description: ")
    s_weight = float(input("Weight: "))
    s_fee = float(input("Delivery Fee: "))
    s_dest = input("Destination: ")
    s_address = read_address()
    standard = StandardShipment(s_code, s_desc, s_weight, s_fee, s_dest, s_address)

   
    print()
    print("--- Enter Express Shipment Data ---")
    e_code = input("Tracking Code: ")
    e_desc = input("Description: ")
    e_weight = float(input("Weight: "))
    e_fee = float(input("Delivery Fee: "))
    e_dest = input("Destination: ")
    e_address = read_address()
    e_extra = float(input("Extra Fee: "))
    express = ExpressShipment(e_code, e_desc, e_weight, e_fee, e_dest, e_address, e_extra)

   
    print()
    print("--- Enter International Shipment Data ---")
    i_code = input("Tracking Code: ")
    i_desc = input("Description: ")
    i_weight = float(input("Weight: "))
    i_fee = float(input("Delivery Fee: "))
    i_dest = input("Destination: ")
    i_address = read_address()
    i_country = input("Destination Country: ")
    i_customs = float(input("Customs Fee: "))
    international = InternationalShipment(
        i_code, i_desc, i_weight, i_fee, i_dest, i_address, i_country, i_customs
    )

    
    print()
    for shipment in [standard, express, international]:
        if center.AddShipment(shipment) == True:
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")

    
    center.PrintAllShipments()

    
    print()
    search_code = input("Enter a tracking code to search: ")
    found = False
    for i in range(20):
        s = center.indexer(i)
        if s != None and s.TrackingCode == search_code:
            print("Shipment Found:")
            s.PrintShipment()
            found = True
            break
    if found == False:
        print("Shipment not found.")

    
    print()
    remove_code = input("Enter a tracking code to remove: ")
    if center.RemoveShipment(remove_code) == True:
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")

   
    center.PrintAllShipments()


main()