from app import db
from models import Food, Exercise, WHOStandard
import logging

def initialize_nutrition_data():
    """Initialize the database with sample food, exercise, and WHO standard data."""
    
    # Check if data already exists
    if Food.query.first() is not None:
        logging.info("Nutrition data already exists, skipping initialization")
        return
    
    logging.info("Initializing nutrition data...")
    
    # Sample food data with comprehensive nutritional information
    foods_data = [
        # Vegan foods
        {'name': 'Brown Rice (cooked)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 123, 'protein_per_100g': 2.6, 'carbs_per_100g': 25, 'fat_per_100g': 0.9, 'fiber_per_100g': 1.8, 'calcium_per_100g': 10, 'iron_per_100g': 0.4, 'potassium_per_100g': 86, 'magnesium_per_100g': 25, 'sodium_per_100g': 1, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Quinoa (cooked)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 120, 'protein_per_100g': 4.4, 'carbs_per_100g': 22, 'fat_per_100g': 1.9, 'fiber_per_100g': 2.8, 'calcium_per_100g': 17, 'iron_per_100g': 1.5, 'potassium_per_100g': 172, 'magnesium_per_100g': 64, 'sodium_per_100g': 7, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Spinach (raw)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 23, 'protein_per_100g': 2.9, 'carbs_per_100g': 3.6, 'fat_per_100g': 0.4, 'fiber_per_100g': 2.2, 'calcium_per_100g': 99, 'iron_per_100g': 2.7, 'potassium_per_100g': 558, 'magnesium_per_100g': 79, 'sodium_per_100g': 79, 'vitamin_c_per_100g': 28.1, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Banana', 'category': 'snack', 'diet_type': 'vegan', 'calories_per_100g': 89, 'protein_per_100g': 1.1, 'carbs_per_100g': 23, 'fat_per_100g': 0.3, 'fiber_per_100g': 2.6, 'calcium_per_100g': 5, 'iron_per_100g': 0.3, 'potassium_per_100g': 358, 'magnesium_per_100g': 27, 'sodium_per_100g': 1, 'vitamin_c_per_100g': 8.7, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Almonds', 'category': 'snack', 'diet_type': 'vegan', 'calories_per_100g': 579, 'protein_per_100g': 21.2, 'carbs_per_100g': 21.6, 'fat_per_100g': 49.9, 'fiber_per_100g': 12.5, 'calcium_per_100g': 269, 'iron_per_100g': 3.7, 'potassium_per_100g': 733, 'magnesium_per_100g': 270, 'sodium_per_100g': 1, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Lentils (cooked)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 116, 'protein_per_100g': 9, 'carbs_per_100g': 20, 'fat_per_100g': 0.4, 'fiber_per_100g': 7.9, 'calcium_per_100g': 19, 'iron_per_100g': 3.3, 'potassium_per_100g': 369, 'magnesium_per_100g': 36, 'sodium_per_100g': 2, 'vitamin_c_per_100g': 1.5, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Chickpeas (cooked)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 164, 'protein_per_100g': 8.9, 'carbs_per_100g': 27.4, 'fat_per_100g': 2.6, 'fiber_per_100g': 7.6, 'calcium_per_100g': 49, 'iron_per_100g': 2.9, 'potassium_per_100g': 291, 'magnesium_per_100g': 48, 'sodium_per_100g': 7, 'vitamin_c_per_100g': 1.3, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Avocado', 'category': 'breakfast', 'diet_type': 'vegan', 'calories_per_100g': 160, 'protein_per_100g': 2, 'carbs_per_100g': 8.5, 'fat_per_100g': 14.7, 'fiber_per_100g': 6.7, 'calcium_per_100g': 12, 'iron_per_100g': 0.6, 'potassium_per_100g': 485, 'magnesium_per_100g': 29, 'sodium_per_100g': 7, 'vitamin_c_per_100g': 10, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Sweet Potato (baked)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 90, 'protein_per_100g': 2, 'carbs_per_100g': 20.7, 'fat_per_100g': 0.2, 'fiber_per_100g': 3.3, 'calcium_per_100g': 38, 'iron_per_100g': 0.7, 'potassium_per_100g': 475, 'magnesium_per_100g': 27, 'sodium_per_100g': 6, 'vitamin_c_per_100g': 19.6, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Oatmeal (cooked)', 'category': 'breakfast', 'diet_type': 'vegan', 'calories_per_100g': 68, 'protein_per_100g': 2.4, 'carbs_per_100g': 12, 'fat_per_100g': 1.4, 'fiber_per_100g': 1.7, 'calcium_per_100g': 9, 'iron_per_100g': 1.2, 'potassium_per_100g': 70, 'magnesium_per_100g': 18, 'sodium_per_100g': 49, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        
        # Vegetarian foods (includes dairy and eggs)
        {'name': 'Greek Yogurt', 'category': 'breakfast', 'diet_type': 'vegetarian', 'calories_per_100g': 97, 'protein_per_100g': 9, 'carbs_per_100g': 3.9, 'fat_per_100g': 5, 'fiber_per_100g': 0, 'calcium_per_100g': 115, 'iron_per_100g': 0.1, 'potassium_per_100g': 141, 'magnesium_per_100g': 11, 'sodium_per_100g': 35, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0.5},
        {'name': 'Whole Milk', 'category': 'breakfast', 'diet_type': 'vegetarian', 'calories_per_100g': 61, 'protein_per_100g': 3.2, 'carbs_per_100g': 4.8, 'fat_per_100g': 3.3, 'fiber_per_100g': 0, 'calcium_per_100g': 113, 'iron_per_100g': 0.1, 'potassium_per_100g': 132, 'magnesium_per_100g': 10, 'sodium_per_100g': 43, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 1.3, 'vitamin_b12_per_100g': 0.5},
        {'name': 'Cheddar Cheese', 'category': 'snack', 'diet_type': 'vegetarian', 'calories_per_100g': 403, 'protein_per_100g': 25, 'carbs_per_100g': 1.3, 'fat_per_100g': 33, 'fiber_per_100g': 0, 'calcium_per_100g': 721, 'iron_per_100g': 0.7, 'potassium_per_100g': 76, 'magnesium_per_100g': 28, 'sodium_per_100g': 653, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0.6, 'vitamin_b12_per_100g': 1.1},
        {'name': 'Eggs (boiled)', 'category': 'breakfast', 'diet_type': 'vegetarian', 'calories_per_100g': 155, 'protein_per_100g': 13, 'carbs_per_100g': 1.1, 'fat_per_100g': 11, 'fiber_per_100g': 0, 'calcium_per_100g': 50, 'iron_per_100g': 1.2, 'potassium_per_100g': 126, 'magnesium_per_100g': 10, 'sodium_per_100g': 124, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 2, 'vitamin_b12_per_100g': 0.9},
        {'name': 'Cottage Cheese', 'category': 'snack', 'diet_type': 'vegetarian', 'calories_per_100g': 98, 'protein_per_100g': 11, 'carbs_per_100g': 3.4, 'fat_per_100g': 4.3, 'fiber_per_100g': 0, 'calcium_per_100g': 83, 'iron_per_100g': 0.1, 'potassium_per_100g': 104, 'magnesium_per_100g': 8, 'sodium_per_100g': 364, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0.4},
        
        # Non-vegetarian foods
        {'name': 'Chicken Breast (grilled)', 'category': 'lunch', 'diet_type': 'non-veg', 'calories_per_100g': 165, 'protein_per_100g': 31, 'carbs_per_100g': 0, 'fat_per_100g': 3.6, 'fiber_per_100g': 0, 'calcium_per_100g': 15, 'iron_per_100g': 0.9, 'potassium_per_100g': 256, 'magnesium_per_100g': 29, 'sodium_per_100g': 74, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0.1, 'vitamin_b12_per_100g': 0.3},
        {'name': 'Salmon (cooked)', 'category': 'dinner', 'diet_type': 'non-veg', 'calories_per_100g': 206, 'protein_per_100g': 22, 'carbs_per_100g': 0, 'fat_per_100g': 12, 'fiber_per_100g': 0, 'calcium_per_100g': 13, 'iron_per_100g': 0.8, 'potassium_per_100g': 628, 'magnesium_per_100g': 30, 'sodium_per_100g': 93, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 11, 'vitamin_b12_per_100g': 3.2},
        {'name': 'Tuna (canned in water)', 'category': 'lunch', 'diet_type': 'non-veg', 'calories_per_100g': 116, 'protein_per_100g': 26, 'carbs_per_100g': 0, 'fat_per_100g': 1, 'fiber_per_100g': 0, 'calcium_per_100g': 4, 'iron_per_100g': 0.8, 'potassium_per_100g': 237, 'magnesium_per_100g': 23, 'sodium_per_100g': 247, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 1.7, 'vitamin_b12_per_100g': 2.5},
        {'name': 'Lean Beef (cooked)', 'category': 'dinner', 'diet_type': 'non-veg', 'calories_per_100g': 250, 'protein_per_100g': 26, 'carbs_per_100g': 0, 'fat_per_100g': 15, 'fiber_per_100g': 0, 'calcium_per_100g': 18, 'iron_per_100g': 2.6, 'potassium_per_100g': 318, 'magnesium_per_100g': 21, 'sodium_per_100g': 72, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 2.6},
        
        # More diverse options
        {'name': 'Broccoli (cooked)', 'category': 'lunch', 'diet_type': 'vegan', 'calories_per_100g': 35, 'protein_per_100g': 2.4, 'carbs_per_100g': 7, 'fat_per_100g': 0.4, 'fiber_per_100g': 3.3, 'calcium_per_100g': 40, 'iron_per_100g': 0.9, 'potassium_per_100g': 293, 'magnesium_per_100g': 25, 'sodium_per_100g': 41, 'vitamin_c_per_100g': 65, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Orange', 'category': 'snack', 'diet_type': 'vegan', 'calories_per_100g': 47, 'protein_per_100g': 0.9, 'carbs_per_100g': 11.8, 'fat_per_100g': 0.1, 'fiber_per_100g': 2.4, 'calcium_per_100g': 40, 'iron_per_100g': 0.1, 'potassium_per_100g': 181, 'magnesium_per_100g': 10, 'sodium_per_100g': 0, 'vitamin_c_per_100g': 53.2, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0},
        {'name': 'Whole Wheat Bread', 'category': 'breakfast', 'diet_type': 'vegan', 'calories_per_100g': 247, 'protein_per_100g': 13, 'carbs_per_100g': 41, 'fat_per_100g': 4.2, 'fiber_per_100g': 7, 'calcium_per_100g': 107, 'iron_per_100g': 2.5, 'potassium_per_100g': 248, 'magnesium_per_100g': 76, 'sodium_per_100g': 472, 'vitamin_c_per_100g': 0, 'vitamin_d_per_100g': 0, 'vitamin_b12_per_100g': 0}
    ]
    
    # Exercise data
    exercises_data = [
        {'name': 'Walking (moderate pace)', 'category': 'cardio', 'calories_per_minute': 3.5, 'description': 'Walking at 3-4 mph on flat surface'},
        {'name': 'Jogging', 'category': 'cardio', 'calories_per_minute': 8.0, 'description': 'Light jogging at 5-6 mph'},
        {'name': 'Running', 'category': 'cardio', 'calories_per_minute': 11.0, 'description': 'Running at 7+ mph'},
        {'name': 'Cycling (moderate)', 'category': 'cardio', 'calories_per_minute': 6.0, 'description': 'Cycling at 12-14 mph'},
        {'name': 'Swimming', 'category': 'cardio', 'calories_per_minute': 9.0, 'description': 'Swimming laps, moderate pace'},
        {'name': 'Push-ups', 'category': 'strength', 'calories_per_minute': 5.0, 'description': 'Standard push-ups'},
        {'name': 'Squats', 'category': 'strength', 'calories_per_minute': 4.5, 'description': 'Bodyweight squats'},
        {'name': 'Plank', 'category': 'strength', 'calories_per_minute': 3.0, 'description': 'Holding plank position'},
        {'name': 'Yoga', 'category': 'flexibility', 'calories_per_minute': 2.5, 'description': 'Hatha yoga practice'},
        {'name': 'Stretching', 'category': 'flexibility', 'calories_per_minute': 2.0, 'description': 'General stretching exercises'},
        {'name': 'Dancing', 'category': 'cardio', 'calories_per_minute': 5.5, 'description': 'General dancing'},
        {'name': 'Jumping Jacks', 'category': 'cardio', 'calories_per_minute': 6.5, 'description': 'Standard jumping jacks'},
    ]
    
    # WHO Standards data (based on WHO/FAO recommendations)
    who_standards_data = [
        # Children (simplified for demo)
        {'age_min': 4, 'age_max': 8, 'gender': 'male', 'calories': 1400, 'protein': 19, 'fiber': 25, 'calcium': 1000, 'iron': 10, 'potassium': 3800, 'magnesium': 130, 'sodium_max': 1900, 'vitamin_c': 25, 'vitamin_d': 15, 'vitamin_b12': 1.2},
        {'age_min': 4, 'age_max': 8, 'gender': 'female', 'calories': 1300, 'protein': 19, 'fiber': 25, 'calcium': 1000, 'iron': 10, 'potassium': 3800, 'magnesium': 130, 'sodium_max': 1900, 'vitamin_c': 25, 'vitamin_d': 15, 'vitamin_b12': 1.2},
        
        # Adolescents
        {'age_min': 9, 'age_max': 13, 'gender': 'male', 'calories': 1800, 'protein': 34, 'fiber': 31, 'calcium': 1300, 'iron': 8, 'potassium': 4500, 'magnesium': 240, 'sodium_max': 2200, 'vitamin_c': 45, 'vitamin_d': 15, 'vitamin_b12': 1.8},
        {'age_min': 9, 'age_max': 13, 'gender': 'female', 'calories': 1600, 'protein': 34, 'fiber': 26, 'calcium': 1300, 'iron': 8, 'potassium': 4500, 'magnesium': 240, 'sodium_max': 2200, 'vitamin_c': 45, 'vitamin_d': 15, 'vitamin_b12': 1.8},
        
        {'age_min': 14, 'age_max': 18, 'gender': 'male', 'calories': 2200, 'protein': 52, 'fiber': 38, 'calcium': 1300, 'iron': 11, 'potassium': 4700, 'magnesium': 410, 'sodium_max': 2300, 'vitamin_c': 75, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        {'age_min': 14, 'age_max': 18, 'gender': 'female', 'calories': 1800, 'protein': 46, 'fiber': 26, 'calcium': 1300, 'iron': 15, 'potassium': 4700, 'magnesium': 360, 'sodium_max': 2300, 'vitamin_c': 65, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        
        # Adults
        {'age_min': 19, 'age_max': 30, 'gender': 'male', 'calories': 2400, 'protein': 56, 'fiber': 38, 'calcium': 1000, 'iron': 8, 'potassium': 4700, 'magnesium': 400, 'sodium_max': 2300, 'vitamin_c': 90, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        {'age_min': 19, 'age_max': 30, 'gender': 'female', 'calories': 2000, 'protein': 46, 'fiber': 25, 'calcium': 1000, 'iron': 18, 'potassium': 4700, 'magnesium': 310, 'sodium_max': 2300, 'vitamin_c': 75, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        
        {'age_min': 31, 'age_max': 50, 'gender': 'male', 'calories': 2300, 'protein': 56, 'fiber': 38, 'calcium': 1000, 'iron': 8, 'potassium': 4700, 'magnesium': 420, 'sodium_max': 2300, 'vitamin_c': 90, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        {'age_min': 31, 'age_max': 50, 'gender': 'female', 'calories': 1900, 'protein': 46, 'fiber': 25, 'calcium': 1000, 'iron': 18, 'potassium': 4700, 'magnesium': 320, 'sodium_max': 2300, 'vitamin_c': 75, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        
        {'age_min': 51, 'age_max': 70, 'gender': 'male', 'calories': 2100, 'protein': 56, 'fiber': 30, 'calcium': 1000, 'iron': 8, 'potassium': 4700, 'magnesium': 420, 'sodium_max': 2300, 'vitamin_c': 90, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        {'age_min': 51, 'age_max': 70, 'gender': 'female', 'calories': 1700, 'protein': 46, 'fiber': 21, 'calcium': 1200, 'iron': 8, 'potassium': 4700, 'magnesium': 320, 'sodium_max': 2300, 'vitamin_c': 75, 'vitamin_d': 15, 'vitamin_b12': 2.4},
        
        # Seniors
        {'age_min': 71, 'age_max': 120, 'gender': 'male', 'calories': 2000, 'protein': 56, 'fiber': 30, 'calcium': 1200, 'iron': 8, 'potassium': 4700, 'magnesium': 420, 'sodium_max': 2300, 'vitamin_c': 90, 'vitamin_d': 20, 'vitamin_b12': 2.4},
        {'age_min': 71, 'age_max': 120, 'gender': 'female', 'calories': 1600, 'protein': 46, 'fiber': 21, 'calcium': 1200, 'iron': 8, 'potassium': 4700, 'magnesium': 320, 'sodium_max': 2300, 'vitamin_c': 75, 'vitamin_d': 20, 'vitamin_b12': 2.4},
    ]
    
    try:
        # Add foods
        for food_data in foods_data:
            food = Food(**food_data)
            db.session.add(food)
        
        # Add exercises
        for exercise_data in exercises_data:
            exercise = Exercise(**exercise_data)
            db.session.add(exercise)
        
        # Add WHO standards
        for who_data in who_standards_data:
            who_standard = WHOStandard(**who_data)
            db.session.add(who_standard)
        
        db.session.commit()
        logging.info("Nutrition data initialized successfully")
        
    except Exception as e:
        logging.error(f"Error initializing nutrition data: {e}")
        db.session.rollback()
