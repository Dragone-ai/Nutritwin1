# Overview

NutriTwin is an AI-powered nutrition tracking application that helps users monitor their daily food intake and compare it against World Health Organization (WHO) nutritional standards. The application allows users to create profiles, log food consumption, and receive personalized dietary recommendations based on their individual characteristics such as age, gender, diet preferences, and activity level.

The app focuses on comprehensive nutrition tracking including macronutrients (calories, protein, carbs, fat) and micronutrients (vitamins and minerals). It supports different dietary preferences (vegan, vegetarian, non-vegetarian) and provides meal-specific logging (breakfast, lunch, dinner, snacks).

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Backend Architecture
- **Framework**: Flask web application with SQLAlchemy ORM
- **Database**: SQLite for development with configurable database URI through environment variables
- **Models**: Three core entities - User, Food, and FoodLog with proper relationships and foreign key constraints
- **Session Management**: Flask sessions with configurable secret key
- **Logging**: Python logging configured at DEBUG level for development

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap for responsive UI
- **Styling**: Bootstrap dark theme with custom CSS for enhanced user experience
- **JavaScript**: Vanilla JavaScript for interactive features including form validation, tooltips, and smooth scrolling
- **Charts**: Chart.js integration for nutrition visualization

## Data Model Design
- **User Model**: Stores personal information (age, gender, weight, height), dietary preferences, and activity levels
- **Food Model**: Comprehensive nutritional database with per-100g values for calories and 12+ nutrients
- **FoodLog Model**: Junction table tracking user food consumption with quantities and meal types
- **Cascade Relationships**: User deletion automatically removes associated food logs

## Recommendation System
- **Nutrition Calculation**: Real-time daily nutrition aggregation from food logs
- **WHO Standards Comparison**: Age and gender-based nutritional requirement matching
- **Deficiency Detection**: Identifies gaps in nutritional intake
- **Food Recommendations**: Suggests foods based on dietary preferences and nutritional needs

## Application Structure
- **Modular Design**: Separate files for models, routes, recommendations, and data initialization
- **Error Handling**: Try-catch blocks with user-friendly flash messages
- **Data Initialization**: Automatic seeding of food database with comprehensive nutritional data

# External Dependencies

## Core Framework Dependencies
- **Flask**: Web framework with SQLAlchemy extension for database operations
- **Werkzeug**: ProxyFix middleware for proper proxy handling

## Frontend Dependencies
- **Bootstrap**: CSS framework loaded via CDN for responsive design
- **Font Awesome**: Icon library for UI enhancement
- **Chart.js**: JavaScript charting library for nutrition data visualization

## Database
- **SQLite**: Default database for development environment
- **PostgreSQL**: Configurable through DATABASE_URL environment variable for production

## Development Tools
- **Python Logging**: Built-in logging for debugging and monitoring
- **Environment Variables**: Configuration management for secrets and database connections