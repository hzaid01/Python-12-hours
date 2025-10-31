class car:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale


    def drive(self):
        print("The {} is driving {}".format(self.model, self.year))

    def stop(self):
        print("The {} has stopped {}".format(self.model, self.year))


    def description(self):
        return "This car is a {} {} in color {}. For sale: {}".format(self.year, self.model, self.color, self.for_sale)    