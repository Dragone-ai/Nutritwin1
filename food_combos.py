# Food combo mappings for NutriTwin
# When user selects a main food, suggest complementary foods

FOOD_COMBOS = {
    # South Indian Combos
    'rice': ['sambar', 'rasam', 'dal', 'curd rice', 'pickle'],
    'idli': ['sambar', 'coconut chutney', 'tomato chutney', 'medu vada'],
    'dosa': ['sambar', 'coconut chutney', 'potato curry', 'tomato chutney'],
    'uttapam': ['sambar', 'coconut chutney', 'tomato chutney'],
    'vada': ['sambar', 'coconut chutney', 'tomato chutney'],
    'sambar': ['rice', 'idli', 'dosa', 'uttapam'],
    'rasam': ['rice', 'papad', 'pickle'],
    'coconut chutney': ['idli', 'dosa', 'uttapam', 'vada'],
    
    # North Indian Combos
    'chapati': ['dal', 'sabzi', 'pickle', 'curd'],
    'naan': ['butter chicken', 'dal makhani', 'paneer curry', 'curry'],
    'biryani': ['raita', 'pickle', 'boiled egg', 'chicken curry'],
    'dal': ['rice', 'chapati', 'naan', 'papad'],
    'rajma': ['rice', 'chapati', 'pickle'],
    'chole': ['bhatura', 'rice', 'pickle'],
    'paneer curry': ['naan', 'chapati', 'rice'],
    
    # International Combos
    'pasta': ['garlic bread', 'salad', 'parmesan cheese'],
    'pizza': ['garlic bread', 'salad', 'soft drink'],
    'burger': ['fries', 'soft drink', 'salad'],
    'sushi': ['miso soup', 'edamame', 'green tea'],
    'ramen': ['gyoza', 'edamame', 'seaweed'],
    'tacos': ['guacamole', 'salsa', 'refried beans'],
    'pad thai': ['spring rolls', 'tom yum soup'],
    'fried rice': ['egg rolls', 'sweet and sour soup'],
    
    # Breakfast Combos
    'toast': ['butter', 'jam', 'eggs', 'coffee'],
    'cereal': ['milk', 'banana', 'orange juice'],
    'pancakes': ['syrup', 'butter', 'berries', 'coffee'],
    'oatmeal': ['banana', 'honey', 'nuts', 'milk'],
    'eggs': ['toast', 'bacon', 'hash browns', 'coffee'],
    
    # Snack Combos
    'tea': ['biscuits', 'samosa', 'pakora', 'sandwich'],
    'coffee': ['cookies', 'cake', 'toast', 'muffin'],
    'chips': ['dip', 'salsa', 'guacamole'],
    'crackers': ['cheese', 'hummus', 'peanut butter'],
    
    # Healthy Combos
    'salad': ['dressing', 'croutons', 'nuts', 'cheese'],
    'smoothie': ['banana', 'berries', 'protein powder', 'yogurt'],
    'quinoa': ['vegetables', 'nuts', 'dressing'],
    'tofu': ['vegetables', 'rice', 'soy sauce'],
    
    # Soup Combos
    'soup': ['bread', 'crackers', 'salad'],
    'minestrone': ['bread', 'parmesan cheese'],
    'tom yum': ['rice', 'pad thai'],
    'miso soup': ['sushi', 'edamame'],
    
    # Rice-based combos
    'fried rice': ['soup', 'spring rolls', 'vegetables'],
    'pulao': ['raita', 'pickle', 'papad'],
    'curd rice': ['pickle', 'papad'],
    
    # Bread-based combos  
    'sandwich': ['chips', 'pickle', 'juice'],
    'burger': ['fries', 'onion rings', 'soft drink'],
    'hot dog': ['fries', 'mustard', 'ketchup'],
    
    # Traditional combinations
    'khichdi': ['curd', 'pickle', 'ghee'],
    'poha': ['tea', 'chutney', 'lime'],
    'upma': ['chutney', 'pickle', 'coffee'],
}

# Additional side items that can be suggested separately
ADDITIONAL_SIDES = {
    'lunch': ['fries', 'salad', 'soup', 'bread', 'papad', 'pickle', 'raita'],
    'dinner': ['salad', 'soup', 'bread', 'rice', 'vegetables', 'raita'],
    'breakfast': ['juice', 'coffee', 'tea', 'fruit', 'yogurt'],
    'snack': ['tea', 'coffee', 'juice', 'nuts', 'fruit']
}

def get_food_combos(food_name, meal_type='lunch'):
    """
    Get food combos for a given food name
    Returns both direct combos and additional sides
    """
    food_name_lower = food_name.lower()
    
    # Find exact matches first
    combos = FOOD_COMBOS.get(food_name_lower, [])
    
    # If no exact match, try partial matches
    if not combos:
        for key in FOOD_COMBOS.keys():
            if key in food_name_lower or food_name_lower in key:
                combos = FOOD_COMBOS[key]
                break
    
    # Get additional sides for the meal type
    additional_sides = ADDITIONAL_SIDES.get(meal_type, [])
    
    return {
        'combos': combos[:3],  # Limit to top 3 combos
        'additional_sides': additional_sides[:4]  # Limit to 4 additional sides
    }

if __name__ == "__main__":
    # Test the combo system
    test_foods = ['rice', 'idli', 'pasta', 'burger', 'unknown food']
    
    for food in test_foods:
        result = get_food_combos(food, 'lunch')
        print(f"\n{food.title()}:")
        print(f"  Combos: {result['combos']}")
        print(f"  Additional sides: {result['additional_sides']}")