class Transaction():
    def __init__(self, id, tr_type, amount, category, description, date):
        self.id = id
        self.tr_type = tr_type
        self.amount = amount
        self.category = category
        self.description = description        
        self.date = date
