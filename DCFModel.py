#Discounted cash flow (DCF) model
#Vibe-coded based on excel model
#Pulls input values from the "Amazon DCF" in my google sheets
#The main difference is in how the cash flows are forecasted
#Both excel and this model use the perpetuity growth method for pv

class Forecast: 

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
            #print(self.revenue)


        print("Revenue forecasted 5 years in the future: " + str(self.revenue))

        for j in range(years):
            self.ebit = self.ebit * self.ebit_growth
            #print(self.ebit)

        print("EBIT forcasted 5 years into the future: " + str(self.ebit))

        #we assume taxes stay constant over time
        #we assume (change in) NWC is constant 

        self.unlevered_fcf = self.ebit - self.taxes + self.da - self.capex - self.change_in_nwc

        print("The unlevered free cash-flow is: " + str(self.unlevered_fcf))


class WACC:

    def __init__(self, debt_value, cost_of_debt, tax_rate, equity_value,
                risk_free_rate, beta, market_risk_premium):
        self.debt_value = debt_value
        self.cost_of_debt = cost_of_debt
        self.tax_rate = tax_rate
        self.equity_value = equity_value
        self.risk_free_rate = risk_free_rate
        self.beta = beta
        self.market_risk_premium = market_risk_premium

    def wacc(self):
        #weighted average cost of capital (discounting factor)
        debt_and_equity = self.debt_value + self.equity_value

        percent_debt = self.debt_value / debt_and_equity
        percent_equity = self.equity_value / debt_and_equity
        print("Percent debt: " + str(percent_debt), "Percent equity: " + str(percent_equity))

        cost_of_equity = self.risk_free_rate + (self.beta * self.market_risk_premium)
        print("The cost of equity: " + str(cost_of_equity))

        the_wacc = (percent_equity*cost_of_equity) + ((percent_debt*self.cost_of_debt) * (1-self.tax_rate))
        print("The WACC: " + str(the_wacc))


class DCF:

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

    forecastinginputs = Forecast(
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

    waccinputs = WACC(
        debt_value=47556, 
        cost_of_debt=0.02,
        tax_rate=0.21, 
        equity_value=1250000,
        risk_free_rate=0.028, 
        beta=1.25, 
        market_risk_premium=0.042
    )
    

    print(forecastinginputs.forcasted_cf())
    print(waccinputs.wacc())
    


if __name__ == "__main__":
    main()



