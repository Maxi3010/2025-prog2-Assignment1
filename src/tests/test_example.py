

from src.model.rentalcompany import RentalCompany
from src.model.property import Property


def test_rental_company_stores_name():
    company = RentalCompany("Test Company")
    assert company.name == "Test Company"
    assert isinstance(company, RentalCompany)


def test_rental_company_adds_property():
    company = RentalCompany("Test Company")
    property = Property()

    company.add_property(property)

    assert company.properties_list == [property]
