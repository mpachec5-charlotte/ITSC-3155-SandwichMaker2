### Data ###

recipes = {
    "small": {
        "ingredients": {
            "bread": 2,  ## slice
            "ham": 4,  ## slice
            "cheese": 4,  ## ounces
        },
        "cost": 1.75,
    },
    "medium": {
        "ingredients": {
            "bread": 4,  ## slice
            "ham": 6,  ## slice
            "cheese": 8,  ## ounces
        },
        "cost": 3.25,
    },
    "large": {
        "ingredients": {
            "bread": 6,  ## slice
            "ham": 8,  ## slice
            "cheese": 12,  ## ounces
        },
        "cost": 5.5,
    }
}

resources = {
    "bread": 12,  ## slice
    "ham": 18,  ## slice
    "cheese": 24,  ## ounces
}


### Complete functions ###

class SandwichMachine:

    def __init__(self, machine_resources):
        self.machine_resources = machine_resources

    def check_resources(self, ingredients):
        for ingredients, amount in ingredients.items():
            if self.machine_resources[ingredients] >= amount:
                continue
            else:
                print(f"Sorry, we are out of {ingredients}.")
                return False
        return True

    def process_coins(self):
        dollars = int(input("How many dollars?: "))
        half = int(input("How many half-dollars?: "))
        quarters = int(input("How many quarters?: "))
        nickels = int(input("How many nickels?: "))
        return dollars + (half * 0.5) + (quarters * 0.25) + (nickels * 0.05)

    def transaction_result(self, coins, cost):
        if coins > cost:
            return True
        else:
            return False

    def make_sandwich(self, sandwich_size, order_ingredients):
        for ingredients, amount in self.machine_resources.items():
            self.machine_resources[ingredients] = amount - order_ingredients[ingredients]

### Make an instance of SandwichMachine class and write the rest of the codes ###

test1 = SandwichMachine(resources)
while True:
    choice = input("What would you like?: (small/medium/large/off/report): ")
    match choice.lower():
        case "off":
            exit()
        case "report":
            print(f"Bread: {test1.machine_resources["bread"]} slice(s)\n"
                  f"Ham: {test1.machine_resources["bread"]} slice(s)\n"
                  f"Cheese: {test1.machine_resources["bread"]} slice(s)\n")
        case "small":
            ingredients = recipes["small"]["ingredients"]
            cost = recipes["small"]["cost"]
            if not test1.check_resources(ingredients):
                continue
            print(f"Please insert payment.")
            amount = test1.process_coins()
            if test1.transaction_result(amount, cost):
                print(f"Your change is: ${amount - cost}")
            else:
                print("Insufficient funds.")
                continue
            test1.make_sandwich(choice, ingredients)
            print(f"Your {choice} sandwich is ready.")
        case "medium":
            ingredients = recipes["medium"]["ingredients"]
            cost = recipes["medium"]["cost"]
            if not test1.check_resources(ingredients):
                continue
            print(f"Please insert payment.")
            amount = test1.process_coins()
            if test1.transaction_result(amount, cost):
                print(f"Your change is: ${amount - cost}")
            else:
                print("Insufficient funds.")
                continue
            test1.make_sandwich(choice, ingredients)
            print(f"Your {choice} sandwich is ready.")
        case "large":
            ingredients = recipes["large"]["ingredients"]
            cost = recipes["large"]["cost"]
            if not test1.check_resources(ingredients):
                continue
            print(f"Please insert payment.")
            amount = test1.process_coins()
            if test1.transaction_result(amount, cost):
                print(f"Your change is: ${amount - cost}")
            else:
                print("Insufficient funds.")
                continue
            test1.make_sandwich(choice, ingredients)
            print(f"Your {choice} sandwich is ready.")