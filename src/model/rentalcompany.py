from .property import Property

class RentalCompany:
    def __init__(self, name: str):
        self.name = name
        self.properties_list: list[Property] = []
        self.contracts: list = []

    def add_property(self, property: Property):
        self.properties_list.append(property)
