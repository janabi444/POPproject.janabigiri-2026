class StockItem:
    stockCategory = "Car accessories"

    def __init__(self, stock_code, quantity, price): 
        self.__stock_code = stock_code
        self.__quantity = quantity
        self.__price = price

    # Getters
    def getStockCode(self):
        return self.__stock_code #private atrributes

    def getQuantity(self):
        return self.__quantity

    def getPriceWithoutVAT(self):
        return self.__price

    # Setters
    def setPrice(self, price):
        self.__price = price

    # VAT
    def getVAT(self):
        return 17.5

    def getPriceWithVAT(self):
        return self.__price * (1 + self.getVAT() / 100)

    # Default info
    def getStockName(self):
        return "Unknown Stock Name"

    def getStockDescription(self):
        return "Unknown Stock Description"

    # Stock operations
    def increaseStock(self, amount):
        if amount < 1:
            print("The error was: Increased item must be greater than or equal to one")
        elif self.__quantity + amount > 100:
            print("The error was: Stock cannot exceed 100 units")
        else:
            self.__quantity += amount

    def sellStock(self, amount):
        if amount < 1:
            print("The error was: Sold item must be greater than or equal to one")
            return False
        elif amount <= self.__quantity:
            self.__quantity -= amount
            return True
        else:
            return False

    def __str__(self):
        return (
            f"Stock Category: {StockItem.stockCategory}\n"
            f"Stock Type: {self.getStockName()}\n"
            f"Description: {self.getStockDescription()}\n"
            f"StockCode: {self.getStockCode()}\n"
            f"PriceWithoutVAT: {self.getPriceWithoutVAT():.2f}\n"
            f"PriceWithVAT: {self.getPriceWithVAT():.2f}\n"
            f"Total unit in stock: {self.getQuantity()}"
        )
