from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amt):
        pass
       
class UPI(Payment):
    def pay(self, amt):
        print(f"Paid {amt} by UPI")
     
# p = Payment() -> TypeError

P = UPI()
P.pay(500)