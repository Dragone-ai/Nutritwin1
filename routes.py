from flask import render_template, request, redirect, url_for, flash, jsonify
from app import app, db
from models import User, Food, FoodLog, Exercise, WHOStandard
from recommendations import get_food_recommendations, get_exercise_recommendations, calculate_daily_nutrition
from datetime import date, datetime
import logging

@app.route('/')
def index():
    users = User.query.all()
    return render_template('index.html', users=users)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if request.method == 'POST':
        try:
            user = User()
            user.name = request.form['name']
            user.age = int(request.form['age'])
            user.gender = request.form['gender']
            user.diet_preference = request.form['diet_preference']
            user.weight = float(request.form.get('weight', 0)) or None
            user.height = float(request.form.get('height', 0)) or None
            user.activity_level = request.form.get('activity_level', 'moderate')
            db.session.add(user)
            db.session.commit()
            flash('Profile created successfully!', 'success')
            return redirect(url_for('dashboard', user_id=user.id))
        except Exception as e:
            logging.error(f"Error creating profile: {e}")
            flash('Error creating profile. Please check your input.', 'error')
    
    return render_template('profile.html')

@app.route('/dashboard/<int:user_id>')
def dashboard(user_id):
    user = User.query.get_or_404(user_id)
    today = date.today()
    
    # Get today's food logs
    today_logs = FoodLog.query.filter_by(user_id=user_id, logged_at=today).all()
    
    # Calculate nutrition for today
    nutrition_data = calculate_daily_nutrition(user, today_logs)
    
    # Get WHO standards for this user
    who_standard = WHOStandard.query.filter(
        WHOStandard.age_min <= user.age,
        WHOStandard.age_max >= user.age,
        WHOStandard.gender == user.gender
    ).first()
    
    # Get recommendations
    food_recommendations = get_food_recommendations(user, nutrition_data, who_standard)
    exercise_recommendations = get_exercise_recommendations(nutrition_data, who_standard)
    
    return render_template('dashboard.html', 
                         user=user, 
                         nutrition_data=nutrition_data, 
                         who_standard=who_standard,
                         food_recommendations=food_recommendations,
                         exercise_recommendations=exercise_recommendations,
                         today_logs=today_logs)

@app.route('/log_food/<int:user_id>', methods=['GET', 'POST'])
def log_food(user_id):
    user = User.query.get_or_404(user_id)
    
    if request.method == 'POST':
        try:
            # Log main food
            main_food_log = FoodLog()
            main_food_log.user_id = user_id
            main_food_log.food_id = int(request.form['food_id'])
            main_food_log.quantity_grams = float(request.form['quantity'])
            main_food_log.meal_type = request.form['meal_type']
            main_food_log.logged_at = datetime.strptime(request.form.get('date', str(date.today())), '%Y-%m-%d').date()
            db.session.add(main_food_log)
            
            # Log additional foods from combos/sides
            additional_food_ids = request.form.getlist('additional_food_ids[]')
            additional_quantities = request.form.getlist('additional_quantities[]')
            additional_meal_types = request.form.getlist('additional_meal_types[]')
            
            foods_logged = 1  # Main food
            
            for i, food_id in enumerate(additional_food_ids):
                if food_id and food_id.isdigit():  # Valid food ID
                    additional_food_log = FoodLog()
                    additional_food_log.user_id = user_id
                    additional_food_log.food_id = int(food_id)
                    additional_food_log.quantity_grams = float(additional_quantities[i]) if i < len(additional_quantities) else 50
                    additional_food_log.meal_type = additional_meal_types[i] if i < len(additional_meal_types) else request.form['meal_type']
                    additional_food_log.logged_at = datetime.strptime(request.form.get('date', str(date.today())), '%Y-%m-%d').date()
                    db.session.add(additional_food_log)
                    foods_logged += 1
            
            db.session.commit()
            flash(f'{foods_logged} food items logged successfully!', 'success')
            return redirect(url_for('dashboard', user_id=user_id))
        except Exception as e:
            logging.error(f"Error logging food: {e}")
            flash('Error logging food. Please check your input.', 'error')
    
    # Get foods based on user's diet preference
    if user.diet_preference == 'vegan':
        foods = Food.query.filter_by(diet_type='vegan').all()
    elif user.diet_preference == 'vegetarian':
        foods = Food.query.filter(Food.diet_type.in_(['vegan', 'vegetarian'])).all()
    else:  # non-veg
        foods = Food.query.all()
    
    return render_template('log_food.html', user=user, foods=foods, date=date)

@app.route('/api/food_search')
def food_search():
    query = request.args.get('q', '')
    diet_preference = request.args.get('diet', 'non-veg')
    
    if not query:
        return jsonify([])
    
    # Filter foods based on diet preference (case-insensitive search)
    if diet_preference == 'vegan':
        foods = Food.query.filter(
            Food.name.ilike(f'%{query}%'),
            Food.diet_type == 'vegan'
        ).limit(10).all()
    elif diet_preference == 'vegetarian':
        foods = Food.query.filter(
            Food.name.ilike(f'%{query}%'),
            Food.diet_type.in_(['vegan', 'vegetarian'])
        ).limit(10).all()
    else:
        foods = Food.query.filter(Food.name.ilike(f'%{query}%')).limit(10).all()
    
    return jsonify([{
        'id': food.id,
        'name': food.name,
        'category': food.category,
        'calories_per_100g': food.calories_per_100g
    } for food in foods])

@app.route('/api/food_combos')
def food_combos():
    """Get food combo suggestions for a selected food"""
    food_name = request.args.get('food_name', '')
    meal_type = request.args.get('meal_type', 'lunch')
    diet_preference = request.args.get('diet', 'non-veg')
    
    if not food_name:
        return jsonify({'combos': [], 'additional_sides': []})
    
    from food_combos import get_food_combos
    combo_suggestions = get_food_combos(food_name, meal_type)
    
    # Find actual food items in database for the suggestions
    combo_foods = []
    additional_foods = []
    
    # Get combo foods from database
    for combo_name in combo_suggestions['combos']:
        # Apply diet filter - use ilike for case-insensitive search
        query = Food.query.filter(Food.name.ilike(f'%{combo_name}%'))
        if diet_preference == 'vegan':
            query = query.filter(Food.diet_type == 'vegan')
        elif diet_preference == 'vegetarian':
            query = query.filter(Food.diet_type.in_(['vegan', 'vegetarian']))
        
        food = query.first()
        if food:
            combo_foods.append({
                'id': food.id,
                'name': food.name,
                'category': food.category,
                'calories_per_100g': food.calories_per_100g
            })
    
    # Get additional side foods
    for side_name in combo_suggestions['additional_sides']:
        query = Food.query.filter(Food.name.ilike(f'%{side_name}%'))
        if diet_preference == 'vegan':
            query = query.filter(Food.diet_type == 'vegan')
        elif diet_preference == 'vegetarian':
            query = query.filter(Food.diet_type.in_(['vegan', 'vegetarian']))
        
        food = query.first()
        if food:
            additional_foods.append({
                'id': food.id,
                'name': food.name,
                'category': food.category,
                'calories_per_100g': food.calories_per_100g
            })
    
    return jsonify({
        'combos': combo_foods,
        'additional_sides': additional_foods
    })

@app.route('/edit_profile/<int:user_id>', methods=['GET', 'POST'])
def edit_profile(user_id):
    user = User.query.get_or_404(user_id)
    
    if request.method == 'POST':
        try:
            user.name = request.form['name']
            user.age = int(request.form['age'])
            user.gender = request.form['gender']
            user.diet_preference = request.form['diet_preference']
            user.weight = float(request.form.get('weight', 0)) or None
            user.height = float(request.form.get('height', 0)) or None
            user.activity_level = request.form.get('activity_level', 'moderate')
            
            db.session.commit()
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('dashboard', user_id=user_id))
        except Exception as e:
            logging.error(f"Error updating profile: {e}")
            flash('Error updating profile. Please check your input.', 'error')
    
    return render_template('profile.html', user=user)

@app.route('/delete_food_log/<int:log_id>')
def delete_food_log(log_id):
    food_log = FoodLog.query.get_or_404(log_id)
    user_id = food_log.user_id
    
    try:
        db.session.delete(food_log)
        db.session.commit()
        flash('Food log deleted successfully!', 'success')
    except Exception as e:
        logging.error(f"Error deleting food log: {e}")
        flash('Error deleting food log.', 'error')
    
    return redirect(url_for('dashboard', user_id=user_id))
