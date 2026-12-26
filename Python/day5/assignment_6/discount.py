def discount():
    prices = [100, 200, 300, 400, 500]
    new_prices = list(map(lambda x: x * 0.90, prices))
    print("Original Prices:", prices)
    print("Discounted Prices:", new_prices)

discount()