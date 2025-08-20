from app import db
from datetime import datetime, date
from sqlalchemy import func

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)  # male, female
    diet_preference = db.Column(db.String(20), nullable=False)  # vegan, vegetarian, non-veg
    weight = db.Column(db.Float)  # in kg
    height = db.Column(db.Float)  # in cm
    activity_level = db.Column(db.String(20), default='moderate')  # low, moderate, high
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    food_logs = db.relationship('FoodLog', backref='user', lazy=True, cascade='all, delete-orphan')

class Food(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # breakfast, lunch, dinner, snack
    diet_type = db.Column(db.String(20), nullable=False)  # vegan, vegetarian, non-veg
    
    # Nutritional values per 100g
    calories_per_100g = db.Column(db.Float, nullable=False)
    protein_per_100g = db.Column(db.Float, default=0)
    carbs_per_100g = db.Column(db.Float, default=0)
    fat_per_100g = db.Column(db.Float, default=0)
    fiber_per_100g = db.Column(db.Float, default=0)
    calcium_per_100g = db.Column(db.Float, default=0)  # mg
    iron_per_100g = db.Column(db.Float, default=0)  # mg
    potassium_per_100g = db.Column(db.Float, default=0)  # mg
    magnesium_per_100g = db.Column(db.Float, default=0)  # mg
    sodium_per_100g = db.Column(db.Float, default=0)  # mg
    vitamin_c_per_100g = db.Column(db.Float, default=0)  # mg
    vitamin_d_per_100g = db.Column(db.Float, default=0)  # mcg
    vitamin_b12_per_100g = db.Column(db.Float, default=0)  # mcg

class FoodLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    food_id = db.Column(db.Integer, db.ForeignKey('food.id'), nullable=False)
    quantity_grams = db.Column(db.Float, nullable=False)
    meal_type = db.Column(db.String(20), nullable=False)  # breakfast, lunch, dinner, snack
    logged_at = db.Column(db.Date, default=date.today)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    food = db.relationship('Food', backref='food_logs')

class Exercise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # cardio, strength, flexibility
    calories_per_minute = db.Column(db.Float, nullable=False)  # approximate for 70kg person
    description = db.Column(db.Text)

class WHOStandard(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    age_min = db.Column(db.Integer, nullable=False)
    age_max = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    
    # Daily recommended values
    calories = db.Column(db.Float, nullable=False)
    protein = db.Column(db.Float, nullable=False)  # g
    fiber = db.Column(db.Float, nullable=False)  # g
    calcium = db.Column(db.Float, nullable=False)  # mg
    iron = db.Column(db.Float, nullable=False)  # mg
    potassium = db.Column(db.Float, nullable=False)  # mg
    magnesium = db.Column(db.Float, nullable=False)  # mg
    sodium_max = db.Column(db.Float, nullable=False)  # mg (maximum recommended)
    vitamin_c = db.Column(db.Float, nullable=False)  # mg
    vitamin_d = db.Column(db.Float, nullable=False)  # mcg
    vitamin_b12 = db.Column(db.Float, nullable=False)  # mcg
