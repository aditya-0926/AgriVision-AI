from data.market_prices import market_prices

def get_crop_from_disease(disease):
    return disease.split("___")[0].replace("_", " ")

def get_market_price(disease):
    crop = get_crop_from_disease(disease)

    for item in market_prices:
        if item.lower() in crop.lower():
            return crop, market_prices[item]

    return crop, "Price not available"