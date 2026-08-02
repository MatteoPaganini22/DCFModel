#Discounted cash flow (DCF) model
#Vibe-coded based on excel model
#Pulls input values from the "Amazon DCF" in my google sheets

class DCF: 

    def __init__(self, revenue, revenue_growth, ebit, ebit_growth, taxes, da, capex, change_in_nwc,
                 unlevered_fcf, present_value_fcf, terminal_value, pv_of_tv, enterprise_value,
                 equity_value, share_price):
        self.revenue = revenue
        self.revenue_growth = revenue_growth
        self.ebit = ebit
        self.ebit_growth = ebit_growth
        self.taxes = taxes
        self.da = da
        self.capex = capex
        self.change_in_nwc = change_in_nwc
        self.unlevered_fcf = unlevered_fcf
        self.present_value_fcf = present_value_fcf
        self.terminal_value = terminal_value
        self.pv_of_tv = pv_of_tv
        self.enterprise_value = enterprise_value
        self.equity_value = equity_value
        self.share_price = share_price

    def forcasted_cf(self):
        #forecasted cf / revenue growth based on parameters
        #in this model, revenue grows exponentially over x number of years

        years = 4 #revenue and ebit growth compounds over 5 years

        for i in range(years):
            self.revenue = self.revenue * self.revenue_growth
            print(self.revenue)


        print("Revenue forecasted 5 years in the future: " + str(self.revenue))

        for j in range(years):
            self.ebit = self.ebit * self.ebit_growth
            print(self.ebit)

        print("EBIT forcasted 5 years into the future " + str(self.ebit))

        #we assume taxes stay constant over time
        #we assume (change in) NWC is constant 

        self.unlevered_fcf = self.ebit - self.taxes + self.da - self.capex - self.change_in_nwc

        print("The unlevered free cash-flow is " + str(self.unlevered_fcf))


    def wacc(self):
        #weighted average cost of capital (discounting factor)
        #it will go here
        pass

    def present_value(self):
        #the value now of cash flows in the future discounted by the WACC back the present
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
    #Feeds parameters into the model

    cashflowinputs = DCF(
        revenue=469822,
        revenue_growth=1.15, #or 15% growth YoY
        ebit=24879,
        ebit_growth=1.38, #or 38% growth YoY
        taxes=12896,
        da=58235,
        capex=65698,
        change_in_nwc= -25176,
        unlevered_fcf=0,
        present_value_fcf=0,
        terminal_value=0,
        pv_of_tv=0,
        enterprise_value=0,
        equity_value=0,
        share_price=0)
    

    print(cashflowinputs.forcasted_cf())
    


if __name__ == "__main__":
    main()



