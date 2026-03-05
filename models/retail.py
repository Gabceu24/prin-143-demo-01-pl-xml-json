import py_serializable

@py_serializable.serializable_class
class Retail:
  def __init__(coffee, *, brand: str, price: str, expiration_date: str, reason: str, expectation: str) -> None:
    coffee._brand = brand
    coffee._price = price
    coffee._expiration_date = expiration_date
    coffee._reason = reason
    coffee._expectation = expectation

  @property
  def brand(coffee) -> str:
    return coffee._brand
  
  @property
  def price(coffee) -> str:
    return coffee._price
  
  @property
  def expiration_date(coffee) -> str:
    return coffee._expiration_date
  
  @property
  def reason(coffee) -> str:
    return coffee._reason
  
  @property
  def expectation(coffee) -> str:
    return coffee._expectation