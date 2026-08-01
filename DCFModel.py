#Discounted cash flow (DCF) model
#Vibe-coded based on excel model

class DCF: 

    def __init__(self, revenue, ebit, taxes, da, capex, change_in_nwc):
        self.revenue = revenue
        self.ebit = ebit
        self.taxes = taxes
        self.da = da
        self.capex = capex
        self.change_in_nwc = change_in_nwc

    def forcasted_cf(self):
        #forecasted cf / revenue growth based on parameters
        #it will go here
        pass


    def wacc(self):
        #weighted average cost of capital (discounting factor)
        #it will go here
        pass

    def present_value(self):
        #the value now of cash flows in the future (discounted by the WACC to the present)
        #it will go here
        pass

    def enterprise_value(self):
        #it will go here
        pass

    def implied_share_price(self):
        #the share price based on the enterprise value (and shares outstanding)
        #it will go here
        pass


def main():
    print("Not currenly in use")

if __name__ == "__main__":
    main()



