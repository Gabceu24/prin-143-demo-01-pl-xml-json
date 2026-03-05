import py_serializable

@py_serializable.serializable_class
class Politics:
  def __init__(politics, *, name: str, position: str, salary: str, number_of_terms: str, expectation: str) -> None:
    politics._name = name
    politics._position = position
    politics._salary = salary
    politics._number_of_terms = number_of_terms
    politics._expectation = expectation

  @property
  def name(politics) -> str:
    return politics._name
  
  @property
  def position(politics) -> str:
    return politics._position
  
  @property
  def expiration_date(politics) -> str:
    return politics._salary
  
  @property
  def reason(politics) -> str:
    return politics._number_of_terms
  
  @property
  def expectation(politics) -> str:
    return politics._expectation