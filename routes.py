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
            food_log = FoodLog()
            food_log.user_id = user_id
            food_log.food_id = int(request.form['food_id'])
            food_log.quantity_grams = float(request.form['quantity'])
            food_log.meal_type = request.form['meal_type']
            food_log.logged_at = datetime.strptime(request.form.get('date', str(date.today())), '%Y-%m-%d').date()
            db.session.add(food_log)
            db.session.commit()
            flash('Food logged successfully!', 'success')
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
    
    # Filter foods based on diet preference
    if diet_preference == 'vegan':
        foods = Food.query.filter(
            Food.name.contains(query),
            Food.diet_type == 'vegan'
        ).limit(10).all()
    elif diet_preference == 'vegetarian':
        foods = Food.query.filter(
            Food.name.contains(query),
            Food.diet_type.in_(['vegan', 'vegetarian'])
        ).limit(10).all()
    else:
        foods = Food.query.filter(Food.name.contains(query)).limit(10).all()
    
    return jsonify([{
        'id': food.id,
        'name': food.name,
        'category': food.category,
        'calories_per_100g': food.calories_per_100g
    } for food in foods])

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
