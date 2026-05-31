from datetime import date
from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Clear existing data (reviews first due to FK constraint)
db.query(models.Review).delete()
db.query(models.Item).delete()
db.commit()

items_data = [
    {
        "name": "Peach Green Tea Latte",
        "restaurant": "Starbucks",
        "category": "Drink",
        "reviews": [
            {"stars": 5, "status": "Tried", "notes": "So refreshing, perfect for summer. The peach flavor is subtle but really nice.", "date_tried": date(2024, 6, 14)},
            {"stars": 4, "status": "Tried", "notes": "Really good but a little sweet for me. Would ask for less syrup next time.", "date_tried": date(2024, 8, 3)},
        ],
    },
    {
        "name": "Brown Sugar Boba Milk Tea",
        "restaurant": "Tiger Sugar",
        "category": "Drink",
        "reviews": [
            {"stars": 5, "status": "Tried", "notes": "Absolutely amazing. The tiger stripes of brown sugar syrup are gorgeous and it tastes incredible.", "date_tried": date(2024, 3, 22)},
            {"stars": 5, "status": "Tried", "notes": "Lived up to the hype. Creamy, sweet, chewy boba. My new go-to.", "date_tried": date(2024, 5, 10)},
        ],
    },
    {
        "name": "Honey Walnut Shrimp Chow Mein",
        "restaurant": "Panda Express",
        "category": "Dish",
        "reviews": [
            {"stars": 3, "status": "Tried", "notes": "Decent for fast food. The shrimp was a little rubbery but the sauce is tasty.", "date_tried": date(2024, 1, 19)},
            {"stars": 4, "status": "Tried", "notes": "Better than I expected. Great combo with the chow mein. Would get again.", "date_tried": date(2024, 4, 7)},
        ],
    },
    {
        "name": "Strawberry Matcha Cake",
        "restaurant": "85°C Bakery",
        "category": "Dessert",
        "reviews": [
            {"stars": 5, "status": "Tried", "notes": "The layers of matcha cream and fresh strawberries are perfect. Not too sweet.", "date_tried": date(2024, 2, 14)},
            {"stars": 4, "status": "Tried", "notes": "Gorgeous cake and delicious. Slightly pricey for the size but worth it for a treat.", "date_tried": date(2024, 7, 20)},
        ],
    },
    {
        "name": "Truffle Fries",
        "restaurant": "The Habit Burger",
        "category": "Other",
        "reviews": [
            {"stars": 4, "status": "Tried", "notes": "Crispy and the truffle oil flavor is there without being overpowering. Good side.", "date_tried": date(2024, 9, 5)},
            {"stars": 2, "status": "Tried", "notes": "Second visit they were soggy and underseasoned. Hit or miss depending on the day.", "date_tried": date(2024, 10, 11)},
        ],
    },
]

for item_data in items_data:
    reviews = item_data.pop("reviews")
    item = models.Item(**item_data)
    db.add(item)
    db.flush()
    for review_data in reviews:
        review = models.Review(item_id=item.id, **review_data)
        db.add(review)

db.commit()
db.close()

print("Seeded 5 items with 2 reviews each.")
