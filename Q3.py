from abc import ABC,abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
  
    @abstractmethod
    def receipt(self):
        pass 

class Gpay (payment):
    def pay(self):
        print("payment through Gpay")

    def receipt(self):
        print("receipt generate gpay")

class CreditCard(payment):
    def pay(self):
        print("payment with creditcard")
    
    def receipt(self):
        print("receipt generate creditcard")

gpay = Gpay()
gpay.pay()
gpay.receipt()

creditcard = CreditCard()
creditcard.pay()
creditcard.receipt()
