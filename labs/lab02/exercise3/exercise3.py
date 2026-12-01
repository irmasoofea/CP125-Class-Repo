
def get_rate_per_kg(destination):
    if destination == "Domestic":
        return 5
    elif destination == "International":
        return 15
    
def get_express_charge(is_express):
    if is_express == "True":
        return 10
    else:
        return 0
    
def calculate_shipping_quote(weight, destination, is_express):
    rate = get_rate_per_kg(destination)
    express_change = get_express_charge(is_express)
    return (weight * rate) + express_change

print(calculate_shipping_quote(5, "Domestic", True))