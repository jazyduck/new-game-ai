import random

class Player:
    """
    A class representing a player in the game, tracking health, food, and money.
    """

    def __init__(self, health=100, food=50, money=0):
        """
        Initialize the player with default or specified values.

        Args:
            health (int): Starting health points (default 100)
            food (int): Starting food points (default 50)
            money (int): Starting money (default 0)
        """
        self.health = health
        self.food = food
        self.money = money

    def take_damage(self, damage):
        """
        Reduce health by the given damage amount.
        Health cannot go below 0.

        Args:
            damage (int): Amount of damage to take
        """
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def heal(self, amount):
        """
        Increase health by the given amount.
        Optionally cap at a max health, but for simplicity, no cap.

        Args:
            amount (int): Amount to heal
        """
        self.health += amount

    def eat(self, amount):
        """
        Increase food by the given amount.

        Args:
            amount (int): Amount of food to add
        """
        self.food += amount

    def consume_food(self, amount):
        """
        Decrease food by the given amount.
        Food cannot go below 0.

        Args:
            amount (int): Amount of food to consume
        """
        self.food -= amount
        if self.food < 0:
            self.food = 0

    def earn_money(self, amount):
        """
        Increase money by the given amount.

        Args:
            amount (int): Amount of money to earn
        """
        self.money += amount

    def spend_money(self, amount):
        """
        Decrease money by the given amount if sufficient funds.
        Returns True if successful, False otherwise.

        Args:
            amount (int): Amount of money to spend

        Returns:
            bool: True if spent successfully, False if insufficient funds
        """
        if self.money >= amount:
            self.money -= amount
            return True
        return False

    def __str__(self):
        """
        String representation of the player.
        """
        return f"Player(health={self.health}, food={self.food}, money={self.money})"


def player_action(player):
    """
    Presents the user with three choices: travel, rest, or hunt.
    Updates the player's state based on the choice.

    Args:
        player (Player): The player instance to update
    """
    print("\nChoose an action:")
    print("1. Travel (consume 10 food, random event occurs)")
    print("2. Rest (heal 20 health, consume 5 food)")
    print("3. Hunt (30% chance of taking 15 damage, otherwise gain 20 food and 10 money)")

    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == '1':
        # Travel
        player.consume_food(10)
        random_event(player)
    elif choice == '2':
        # Rest
        player.heal(20)
        player.consume_food(5)
        print("You rested and regained 20 health.")
    elif choice == '3':
        # Hunt
        if random.random() < 0.3:  # 30% chance
            player.take_damage(15)
            print("You were injured while hunting! Lost 15 health.")
        else:
            player.eat(20)
            player.earn_money(10)
            print("Successful hunt! Gained 20 food and 10 money.")
    else:
        print("Invalid choice. No action taken.")

    print(f"Current state: {player}")


def random_event(player):
    """
    Triggers a random event during travel, affecting the player's state.

    Args:
        player (Player): The player instance to update
    """
    events = [
        ("oxen died", lambda p: (p.consume_food(20), print("Your oxen died! Lost 20 food."))),
        ("found water", lambda p: (p.eat(15), print("You found water! Gained 15 food."))),
        ("found gold", lambda p: (p.earn_money(25), print("You found gold! Gained 25 money."))),
        ("bandits attacked", lambda p: (p.take_damage(10), print("Bandits attacked! Lost 10 health."))),
        ("nothing happened", lambda p: print("Nothing eventful happened on this leg of the journey.")),
    ]
    event_name, effect = random.choice(events)
    print(f"Random event: {event_name}")
    effect(player)