import py_serializable

from models import banking, politics

@py_serializable.serializable_class
class Entertainment:
  def __init__(entertainment, *, name: str, position: str, salary: str, number_of_terms: str, expectation: str) -> None:
    entertainment._name = name
    entertainment._position = position
    entertainment._salary = salary
    entertainment._number_of_terms = number_of_terms
    entertainment._expectation = expectation

  @property
  def name(entertainment) -> str:
    return entertainment._name
  
  @property
  def position(entertainment) -> str:
    return entertainment._position
  
  @property
  def expiration_date(entertainment) -> str:
    return entertainment._salary
  
  @property
  def reason(entertainment) -> str:
    return entertainment._number_of_terms
  
  @property
  def expectation(entertainment) -> str:
    return entertainment._expectation