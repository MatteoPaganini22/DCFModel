#Discounted cash flow (DCF) model
#Vibe-coded based on excel model
#Pulls input values from the "Amazon DCF" in my google sheets
#The main difference is in how the cash flows are forecasted
#Both excel and this model use the perpetuity growth method for pv

class DCFModel:

    def __init__(self, revenue, revenue_growth, ebit, ebit_growth, taxes, da, capex, change_in_nwc,
                 debt_value, cost_of_debt, tax_rate, equity_value,
                 risk_free_rate, beta, market_risk_premium):
        self.revenue = revenue
        self.revenue_growth = revenue_growth
        self.ebit = ebit
        self.ebit_growth = ebit_growth
        self.taxes = taxes
        self.da = da
        self.capex = capex
        self.change_in_nwc = change_in_nwc

        self.debt_value = debt_value
        self.cost_of_debt = cost_of_debt
        self.tax_rate = tax_rate
        self.equity_value = equity_value
        self.risk_free_rate = risk_free_rate
        self.beta = beta
        self.market_risk_premium = market_risk_premium

        self.years = 4 #revenue and ebit growth compounds over 5 years

    def forcasted_cf(self):
        #forecasted cf / revenue growth based on parameters
        #in this model, revenue grows exponentially over x number of years

        for i in range(self.years):
            self.revenue = self.revenue * self.revenue_growth

        print("Revenue forecasted 5 years in the future: " + str(self.revenue))

        for j in range(self.years):
            self.ebit = self.ebit * self.ebit_growth

        print("EBIT forcasted 5 years into the future: " + str(self.ebit))

        #we assume taxes stay constant over time
        #we assume (change in) NWC is constant

        self.unlevered_fcf = self.ebit - self.taxes + self.da - self.capex - self.change_in_nwc

        print("The unlevered free cash-flow is: " + str(self.unlevered_fcf))

        return self.unlevered_fcf

    def wacc(self):
        #weighted average cost of capital (discounting factor)
        debt_and_equity = self.debt_value + self.equity_value

        percent_debt = self.debt_value / debt_and_equity
        percent_equity = self.equity_value / debt_and_equity
        print("Percent debt: " + str(percent_debt), "Percent equity: " + str(percent_equity))

        cost_of_equity = self.risk_free_rate + (self.beta * self.market_risk_premium)
        print("The cost of equity: " + str(cost_of_equity))

        self.the_wacc = (percent_equity * cost_of_equity) + ((percent_debt * self.cost_of_debt) * (1 - self.tax_rate))
        print("The WACC: " + str(self.the_wacc))

        return self.the_wacc

    def present_value(self):
        #the value now of cash flows in the future discounted by the WACC back the present
        #relies on forcasted_cf() and wacc() having already been run, since it
        #pulls self.unlevered_fcf and self.the_wacc that they set

        self.pv_fcf = self.unlevered_fcf / (1 + self.the_wacc) ** self.years
        print("The present value of FCF: " + str(self.pv_fcf))

        return self.pv_fcf

    def enterprise_value(self):
        #it will go here
        pass

    def implied_share_price(self):
        #the share price based on the enterprise value (and shares outstanding)
        #it will go here
        pass


def main():
    #Feeds parameters into the model

    dcf = DCFModel(
        revenue=469822,
        revenue_growth=1.15, #or 15% growth YoY
        ebit=24879,
        ebit_growth=1.38, #or 38% growth YoY
        taxes=12896,
        da=58235,
        capex=65698,
        change_in_nwc=-25176,

        debt_value=47556,
        cost_of_debt=0.02,
        tax_rate=0.21,
        equity_value=1250000,
        risk_free_rate=0.028,
        beta=1.25,
        market_risk_premium=0.042
    )

    dcf.forcasted_cf()
    dcf.wacc()
    dcf.present_value()


if __name__ == "__main__":
    main()