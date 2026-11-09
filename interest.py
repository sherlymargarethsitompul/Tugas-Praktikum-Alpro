def compound_interest(principal, rate, time):
    # Future value = principal * (1 + rate)^time
    return principal * ((1 + rate) ** time)

def simple_interest(principal, rate, time):
    # Future value = principal + (principal * rate * time)
    return principal + (principal * rate * time)