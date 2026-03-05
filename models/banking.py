import py_serializable

from models import politics

@py_serializable.serializable_class
class Banking:
  def __init__(banking, *, name: str, position: str, salary: str, number_of_terms: str, expectation: str) -> None:
    banking._name = name
    banking._position = position
    banking._salary = salary
    banking._number_of_terms = number_of_terms
    banking._expectation = expectation

  @property
  def name(banking) -> str:
    return banking._name
  
  @property
  def position(banking) -> str:
    return banking._position
  
  @property
  def expiration_date(banking) -> str:
    return banking._salary
  
  @property
  def reason(banking) -> str:
    return banking._number_of_terms
  
  @property
  def expectation(banking) -> str:
    return banking._expectation