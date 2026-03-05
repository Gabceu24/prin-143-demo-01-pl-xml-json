import py_serializable

@py_serializable.serializable_class
class University:
  def __init__(university, *, name: str, location: str, established: str, enrollment: str, expectation: str) -> None:
    university._name = name
    university._location = location
    university._established = established
    university._enrollment = enrollment
    university._expectation = expectation

  @property
  def name(university) -> str:
    return university._name
  
  @property
  def location(university) -> str:
    return university._location
  
  @property
  def establishment(university) -> str:
    return university._established
  
  @property
  def enrollment(university) -> str:
    return university._enrollment
  
  @property
  def expectation(university) -> str:
    return university._expectation 