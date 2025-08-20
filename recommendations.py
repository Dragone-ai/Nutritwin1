from models import Food, Exercise, WHOStandard
from sqlalchemy import func
import logging

def calculate_daily_nutrition(user, food_logs):
    """Calculate total nutrition intake for the day from food logs."""
    nutrition = {
        'calories': 0,
        'protein': 0,
        'carbs': 0,
        'fat': 0,
        'fiber': 0,
        'calcium': 0,
        'iron': 0,
        'potassium': 0,
        'magnesium': 0,
        'sodium': 0,
        'vitamin_c': 0,
        'vitamin_d': 0,
        'vitamin_b12': 0
    }
    
    for log in food_logs:
        multiplier = log.quantity_grams / 100.0  # Convert to per gram basis
        
        nutrition['calories'] += log.food.calories_per_100g * multiplier
        nutrition['protein'] += log.food.protein_per_100g * multiplier
        nutrition['carbs'] += log.food.carbs_per_100g * multiplier
        nutrition['fat'] += log.food.fat_per_100g * multiplier
        nutrition['fiber'] += log.food.fiber_per_100g * multiplier
        nutrition['calcium'] += log.food.calcium_per_100g * multiplier
        nutrition['iron'] += log.food.iron_per_100g * multiplier
        nutrition['potassium'] += log.food.potassium_per_100g * multiplier
        nutrition['magnesium'] += log.food.magnesium_per_100g * multiplier
        nutrition['sodium'] += log.food.sodium_per_100g * multiplier
        nutrition['vitamin_c'] += log.food.vitamin_c_per_100g * multiplier
        nutrition['vitamin_d'] += log.food.vitamin_d_per_100g * multiplier
        nutrition['vitamin_b12'] += log.food.vitamin_b12_per_100g * multiplier
    
    return nutrition

def get_food_recommendations(user, nutrition_data, who_standard):
    """Get food recommendations based on missing nutrients and diet preferences."""
    if not who_standard:
        return []
    
    recommendations = []
    
    # Calculate deficiencies
    deficiencies = {}
    if nutrition_data['calories'] < who_standard.calories * 0.9:  # 10% tolerance
        deficiencies['calories'] = who_standard.calories - nutrition_data['calories']
    if nutrition_data['protein'] < who_standard.protein * 0.9:
        deficiencies['protein'] = who_standard.protein - nutrition_data['protein']
    if nutrition_data['fiber'] < who_standard.fiber * 0.9:
        deficiencies['fiber'] = who_standard.fiber - nutrition_data['fiber']
    if nutrition_data['calcium'] < who_standard.calcium * 0.9:
        deficiencies['calcium'] = who_standard.calcium - nutrition_data['calcium']
    if nutrition_data['iron'] < who_standard.iron * 0.9:
        deficiencies['iron'] = who_standard.iron - nutrition_data['iron']
    if nutrition_data['potassium'] < who_standard.potassium * 0.9:
        deficiencies['potassium'] = who_standard.potassium - nutrition_data['potassium']
    if nutrition_data['magnesium'] < who_standard.magnesium * 0.9:
        deficiencies['magnesium'] = who_standard.magnesium - nutrition_data['magnesium']
    if nutrition_data['vitamin_c'] < who_standard.vitamin_c * 0.9:
        deficiencies['vitamin_c'] = who_standard.vitamin_c - nutrition_data['vitamin_c']
    if nutrition_data['vitamin_d'] < who_standard.vitamin_d * 0.9:
        deficiencies['vitamin_d'] = who_standard.vitamin_d - nutrition_data['vitamin_d']
    if nutrition_data['vitamin_b12'] < who_standard.vitamin_b12 * 0.9:
        deficiencies['vitamin_b12'] = who_standard.vitamin_b12 - nutrition_data['vitamin_b12']
    
    # Add nutrient interaction warnings for high intakes
    interaction_warnings = get_nutrient_interaction_recommendations(nutrition_data, who_standard, user.diet_preference)
    recommendations.extend(interaction_warnings)
    
    # Handle high sodium
    if nutrition_data['sodium'] > who_standard.sodium_max:
        # Recommend potassium-rich foods to counteract sodium
        potassium_foods = get_nutrient_rich_foods('potassium', user.diet_preference, limit=3)
        for food in potassium_foods:
            recommendations.append({
                'food': food,
                'reason': f'High sodium detected ({nutrition_data["sodium"]:.0f}mg). {food.name} is rich in potassium which helps balance sodium.',
                'type': 'balance'
            })
    
    # Get foods for each deficiency
    for nutrient, deficit in deficiencies.items():
        if nutrient == 'calories':
            # For calorie deficit, recommend calorie-dense healthy foods
            calorie_foods = get_nutrient_rich_foods('calories', user.diet_preference, limit=2)
            for food in calorie_foods:
                recommendations.append({
                    'food': food,
                    'reason': f'You need {deficit:.0f} more calories. {food.name} provides {food.calories_per_100g} calories per 100g.',
                    'type': 'deficiency'
                })
        else:
            nutrient_foods = get_nutrient_rich_foods(nutrient, user.diet_preference, limit=2)
            for food in nutrient_foods:
                nutrient_value = getattr(food, f'{nutrient}_per_100g', 0)
                unit = get_nutrient_unit(nutrient)
                recommendations.append({
                    'food': food,
                    'reason': f'You need {deficit:.1f}{unit} more {nutrient.replace("_", " ")}. {food.name} provides {nutrient_value:.1f}{unit} per 100g.',
                    'type': 'deficiency'
                })
    
    return recommendations[:8]  # Limit to 8 recommendations

def get_exercise_recommendations(nutrition_data, who_standard):
    """Get exercise recommendations if calories are exceeded."""
    if not who_standard:
        return []
    
    recommendations = []
    
    calorie_excess = nutrition_data['calories'] - who_standard.calories
    if calorie_excess > 100:  # More than 100 calories over limit
        exercises = Exercise.query.filter(
            Exercise.category.in_(['cardio', 'strength'])
        ).order_by(Exercise.calories_per_minute.desc()).limit(5).all()
        
        for exercise in exercises:
            minutes_needed = calorie_excess / exercise.calories_per_minute
            recommendations.append({
                'exercise': exercise,
                'minutes': int(minutes_needed),
                'calories_burned': int(minutes_needed * exercise.calories_per_minute),
                'reason': f'You consumed {calorie_excess:.0f} excess calories. {exercise.name} for {int(minutes_needed)} minutes can help burn these calories.'
            })
    
    return recommendations

def get_nutrient_rich_foods(nutrient, diet_preference, limit=5):
    """Get foods rich in a specific nutrient based on diet preference."""
    
    # Map nutrient names to database columns
    nutrient_column_map = {
        'calories': 'calories_per_100g',
        'protein': 'protein_per_100g',
        'fiber': 'fiber_per_100g',
        'calcium': 'calcium_per_100g',
        'iron': 'iron_per_100g',
        'potassium': 'potassium_per_100g',
        'magnesium': 'magnesium_per_100g',
        'vitamin_c': 'vitamin_c_per_100g',
        'vitamin_d': 'vitamin_d_per_100g',
        'vitamin_b12': 'vitamin_b12_per_100g'
    }
    
    column_name = nutrient_column_map.get(nutrient)
    if not column_name:
        return []
    
    # Build query based on diet preference
    query = Food.query
    
    if diet_preference == 'vegan':
        query = query.filter(Food.diet_type == 'vegan')
    elif diet_preference == 'vegetarian':
        query = query.filter(Food.diet_type.in_(['vegan', 'vegetarian']))
    # For non-veg, no filter needed
    
    # Order by the nutrient content and limit results
    column = getattr(Food, column_name)
    foods = query.filter(column > 0).order_by(column.desc()).limit(limit).all()
    
    return foods

def get_nutrient_unit(nutrient):
    """Get the unit for a specific nutrient."""
    units = {
        'calories': ' kcal',
        'protein': 'g',
        'fiber': 'g',
        'calcium': 'mg',
        'iron': 'mg',
        'potassium': 'mg',
        'magnesium': 'mg',
        'vitamin_c': 'mg',
        'vitamin_d': 'mcg',
        'vitamin_b12': 'mcg'
    }
    return units.get(nutrient, '')


def get_nutrient_interaction_recommendations(nutrition_data, who_standard, diet_preference):
    """Generate recommendations for managing high nutrient intakes and interactions."""
    recommendations = []
    
    # High Fiber intake warnings
    fiber_actual = nutrition_data['fiber']
    fiber_target = who_standard.fiber
    if fiber_actual > fiber_target * 1.5:  # 150% of target
        recommendations.append({
            'food': None,
            'reason': '🌾 High Fiber Alert: May reduce absorption of iron, zinc, calcium, and magnesium. Increase fluid intake to prevent constipation.',
            'type': 'warning'
        })
        
        # Suggest iron-rich foods based on diet
        iron_foods = get_nutrient_rich_foods('iron', diet_preference, limit=2)
        for food in iron_foods:
            recommendations.append({
                'food': food,
                'reason': f'Balance high fiber with iron sources: {food.name} provides {food.iron_per_100g:.1f}mg iron per 100g.',
                'type': 'balance'
            })
    
    # High Magnesium intake warnings  
    magnesium_actual = nutrition_data['magnesium']
    magnesium_target = who_standard.magnesium
    if magnesium_actual > magnesium_target * 1.5:  # 150% of target
        recommendations.append({
            'food': None,
            'reason': '⚡ High Magnesium Alert: Very high levels may cause digestive issues. Balance with calcium for proper muscle function.',
            'type': 'warning'
        })
        
        # Suggest calcium sources based on diet
        calcium_foods = get_nutrient_rich_foods('calcium', diet_preference, limit=2)
        for food in calcium_foods:
            recommendations.append({
                'food': food,
                'reason': f'Balance high magnesium with calcium: {food.name} provides {food.calcium_per_100g:.0f}mg calcium per 100g.',
                'type': 'balance'
            })
    
    # High Calcium intake warnings
    calcium_actual = nutrition_data['calcium']
    calcium_target = who_standard.calcium
    if calcium_actual > calcium_target * 1.3:  # 130% of target (lower threshold as calcium excess is more concerning)
        recommendations.append({
            'food': None,
            'reason': '🦴 High Calcium Alert: May reduce iron & magnesium absorption, risk of kidney stones. Ensure vitamin D and potassium intake.',
            'type': 'warning'
        })
        
        # Suggest potassium-rich fruits to prevent stones
        potassium_foods = get_nutrient_rich_foods('potassium', diet_preference, limit=2)
        for food in potassium_foods:
            if 'fruit' in food.name.lower() or food.name.lower() in ['banana', 'orange', 'potato']:
                recommendations.append({
                    'food': food,
                    'reason': f'Balance high calcium with potassium: {food.name} helps prevent kidney stones with {food.potassium_per_100g:.0f}mg potassium per 100g.',
                    'type': 'balance'
                })
    
    return recommendations
