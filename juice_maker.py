def juice_maker(fruit):
    return f"{fruit} 🧃"

def add_ice(juice):
    return f"{juice} 🧊"

def add_sugar(cold_juice):
    return f"{cold_juice} 🍭"

fruit_input = "🍓"
juice_output = juice_maker(fruit_input)
cold_juice_output = add_ice(juice_output)
product_juice_output = add_sugar(cold_juice_output)

print(product_juice_output)

 