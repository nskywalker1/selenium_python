from dataclasses import dataclass, field
import uuid


@dataclass
class UserData:
    """Клас для зберігання даних користувача, необхідних для реєстрації."""

    name: str = "Nazar"
    email: str = field(default_factory=lambda: f"test_{uuid.uuid4().hex[:6]}@gmail.com")
    password: str = "TestPass123"
    day: str = "15"
    month: str = "June"
    year: str = "2000"
    newsletter: bool = True
    special_offers: bool = True
    first_name: str = "Nazar"
    last_name: str = "Rachkivskiy"
    address1: str = "Main Street 12"
    country: str = "India"
    city: str = "Odessa"
    state: str = "State1"
    zipcode: str = "65000"
    mobile: str = "123456789"
