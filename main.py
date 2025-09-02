import streamlit as st
import random
from collections import defaultdict
import pandas as pd
import plotly.express as px

# Define the foods list
foods = [
    {'name': 'Moong Dal Chilla', 'calories': 180, 'protein': 12, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Grilled Paneer Tikka', 'calories': 250, 'protein': 18, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Sprouts Salad', 'calories': 150, 'protein': 10, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Quinoa Khichdi', 'calories': 280, 'protein': 12, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Paneer Bhurji', 'calories': 350, 'protein': 18, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Grilled Chicken Breast', 'calories': 220, 'protein': 35, 'type': 'non-veg', 'meal_time': 'lunch'},
    {'name': 'Boiled Eggs', 'calories': 80, 'protein': 6, 'type': 'non-veg', 'meal_time': 'breakfast'},
    {'name': 'Egg Bhurji', 'calories': 200, 'protein': 14, 'type': 'non-veg', 'meal_time': 'breakfast'},
    {'name': 'Dahi (Greek Yogurt)', 'calories': 120, 'protein': 10, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Tandoori Chicken', 'calories': 300, 'protein': 40, 'type': 'non-veg', 'meal_time': 'dinner'},
    {'name': 'Soya Chunks Stir-fry', 'calories': 200, 'protein': 20, 'type': 'veg', 'meal_time': 'dinner'},
    {'name': 'Methi Thepla', 'calories': 150, 'protein': 8, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Vegetable Raita', 'calories': 100, 'protein': 5, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Chickpea Salad', 'calories': 250, 'protein': 12, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Masoor Dal Soup', 'calories': 200, 'protein': 14, 'type': 'veg', 'meal_time': 'dinner'},
    {'name': 'Ragi Roti', 'calories': 100, 'protein': 3, 'type': 'veg', 'meal_time': 'dinner'},
    {'name': 'Vegetable Oats Upma', 'calories': 250, 'protein': 10, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Sattu Drink', 'calories': 150, 'protein': 12, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Peanut Chutney', 'calories': 100, 'protein': 5, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Palak Paneer', 'calories': 200, 'protein': 15, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Chole (Chickpeas)', 'calories': 280, 'protein': 12, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Besan Chilla', 'calories': 180, 'protein': 10, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Egg Curry', 'calories': 250, 'protein': 18, 'type': 'non-veg', 'meal_time': 'dinner'},
    {'name': 'Oats and Almonds Porridge', 'calories': 200, 'protein': 7, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Ragi Malt', 'calories': 150, 'protein': 8, 'type': 'veg', 'meal_time': 'breakfast'},
    {'name': 'Millet Khichdi', 'calories': 250, 'protein': 10, 'type': 'veg', 'meal_time': 'dinner'},
    {'name': 'Bajra Roti', 'calories': 150, 'protein': 4, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Dal Tadka', 'calories': 200, 'protein': 9, 'type': 'veg', 'meal_time': 'lunch'},
    {'name': 'Murgh Malai Kebab', 'calories': 320, 'protein': 42, 'type': 'non-veg', 'meal_time': 'dinner'}
]

# Map days of the week for printing
days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Function to generate a weekly meal plan
def generate_weekly_meal_plan(daily_target_calories, daily_target_protein, foods, avoid_non_veg_days, compulsory_meals, num_days=7):
    meal_plan = defaultdict(lambda: {'Breakfast': [], 'Lunch': [], 'Dinner': []})
    total_calories = 0
    total_protein = 0
    previous_day_meals = defaultdict(lambda: {'Breakfast': set(), 'Lunch': set(), 'Dinner': set()})
    current_day_meals = defaultdict(lambda: {'Breakfast': set(), 'Lunch': set(), 'Dinner': set()})

    def find_best_meal(target_calories, target_protein, available_meals, allow_non_veg, day, slot):
        possible_meals = [food for food in available_meals 
                          if food['name'] not in previous_day_meals[slot]
                          and food['name'] not in current_day_meals[slot]
                          and food['meal_time'].capitalize() == slot]
        if not allow_non_veg:
            possible_meals = [food for food in possible_meals if food['type'] == 'veg']
        if possible_meals:
            return min(possible_meals, key=lambda x: abs(target_calories - x['calories']) + abs(target_protein - x['protein']))
        return None

    for day_index in range(num_days):
        current_day = days_of_week[day_index]
        allow_non_veg = (day_index not in avoid_non_veg_days)
        
        daily_calories = 0
        daily_protein = 0
        current_day_meals = defaultdict(set)
        
        for slot in ['Breakfast', 'Lunch', 'Dinner']:
            # Add compulsory meals if they match the slot
            for compulsory_meal in compulsory_meals:
                if compulsory_meal['meal_time'].capitalize() == slot:
                    meal_plan[current_day][slot].append(compulsory_meal['name'])
                    daily_calories += compulsory_meal['calories']
                    daily_protein += compulsory_meal['protein']
                    current_day_meals[slot].add(compulsory_meal['name'])

            slot_calories = daily_target_calories // 3 - daily_calories
            slot_protein = daily_target_protein // 3 - daily_protein
            
            while slot_calories > 0 and slot_protein > 0:
                meal = find_best_meal(slot_calories, slot_protein, foods, allow_non_veg, current_day, slot)
                if meal:
                    meal_plan[current_day][slot].append(meal['name'])
                    current_day_meals[slot].add(meal['name'])
                    slot_calories -= meal['calories']
                    slot_protein -= meal['protein']
                    daily_calories += meal['calories']
                    daily_protein += meal['protein']
                else:
                    break
            
            # Ensure at least one meal per slot
            if not meal_plan[current_day][slot]:
                fallback_meals = [food for food in foods if food['meal_time'].capitalize() == slot
                                  and food['name'] not in previous_day_meals[slot]
                                  and food['name'] not in current_day_meals[slot]]
                if allow_non_veg:
                    fallback_meal = random.choice(fallback_meals) if fallback_meals else random.choice(foods)
                else:
                    veg_fallback_meals = [food for food in fallback_meals if food['type'] == 'veg']
                    fallback_meal = random.choice(veg_fallback_meals) if veg_fallback_meals else random.choice([food for food in foods if food['type'] == 'veg'])
                meal_plan[current_day][slot].append(fallback_meal['name'])
                current_day_meals[slot].add(fallback_meal['name'])
                daily_calories += fallback_meal['calories']
                daily_protein += fallback_meal['protein']
        
        # Add additional meals to meet daily targets, prioritizing lunch and dinner
        while daily_calories < daily_target_calories or daily_protein < daily_target_protein:
            for slot in ['Lunch', 'Dinner']:  # Prioritize lunch and dinner
                additional_meal = find_best_meal(daily_target_calories - daily_calories, daily_target_protein - daily_protein, foods, allow_non_veg, current_day, slot)
                if additional_meal:
                    meal_plan[current_day][slot].append(additional_meal['name'])
                    current_day_meals[slot].add(additional_meal['name'])
                    daily_calories += additional_meal['calories']
                    daily_protein += additional_meal['protein']
                    if daily_calories >= daily_target_calories and daily_protein >= daily_target_protein:
                        break
            
            # If still not met, try adding to breakfast as a last resort
            if daily_calories < daily_target_calories or daily_protein < daily_target_protein:
                additional_meal = find_best_meal(daily_target_calories - daily_calories, daily_target_protein - daily_protein, foods, allow_non_veg, current_day, 'Breakfast')
                if additional_meal:
                    meal_plan[current_day]['Breakfast'].append(additional_meal['name'])
                    current_day_meals['Breakfast'].add(additional_meal['name'])
                    daily_calories += additional_meal['calories']
                    daily_protein += additional_meal['protein']
            
            # Break if we can't add any more meals
            if daily_calories >= daily_target_calories and daily_protein >= daily_target_protein:
                break

        total_calories += daily_calories
        total_protein += daily_protein
        
        # Update previous_day_meals for the next iteration
        previous_day_meals = current_day_meals

    return meal_plan, total_calories, total_protein

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 2rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
    }
    .meal-plan {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-top: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .meal-slot {
        margin-bottom: 0.5rem;
    }
    .meal-item {
        background-color: #007bff;
        color: white;
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        display: inline-block;
        margin-right: 0.5rem;
        margin-bottom: 0.25rem;
    }
    .summary {
        background-color: #d1ecf1;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-top: 1rem;
    }
    .day-header {
        background-color: #343a40;
        color: white;
        padding: 0.5rem;
        border-radius: 0.25rem;
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Streamlit app structure
st.title("Weekly Meal Planner")
st.write("Plan your meals for the week with personalized calorie and protein targets.")

# Input logic
daily_calories_target = st.number_input("Enter daily calorie target:", min_value=500, max_value=5000, value=2000, step=100)
daily_protein_target = st.number_input("Enter daily protein target (in grams):", min_value=20, max_value=300, value=60, step=10)
avoid_non_veg_days = st.multiselect("Select days to avoid non-veg food:", options=list(range(7)), format_func=lambda x: days_of_week[x])

# Dropdown for compulsory meal items
food_names = [food['name'] for food in foods]
compulsory_meal_names = st.multiselect("Select compulsory meal items (optional):", options=food_names)
compulsory_meals = [food for food in foods if food['name'] in compulsory_meal_names]

# Meal plan generation button and logic
if st.button("Generate Meal Plan"):
    try:
        with st.spinner("Generating your meal plan..."):
            meal_plan, total_calories, total_protein = generate_weekly_meal_plan(daily_calories_target, daily_protein_target, foods, avoid_non_veg_days, compulsory_meals)
        
        # Display the meal plan
        st.subheader("Your Weekly Meal Plan")
        
        for day in days_of_week:
            with st.container():
                st.markdown(f'<div class="meal-plan">', unsafe_allow_html=True)
                st.markdown(f'<div class="day-header">{day}</div>', unsafe_allow_html=True)
                for slot in ['Breakfast', 'Lunch', 'Dinner']:
                    meals = meal_plan[day][slot]
                    st.markdown(f'<div class="meal-slot"><strong>{slot}:</strong></div>', unsafe_allow_html=True)
                    if meals:
                        meal_html = " ".join([f'<span class="meal-item">{meal}</span>' for meal in meals])
                        st.markdown(meal_html, unsafe_allow_html=True)
                    else:
                        st.markdown('<span class="meal-item">None</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('<br>', unsafe_allow_html=True)

        # Display total calories and protein
        st.markdown('<div class="summary">', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Calories for the Week", f"{total_calories} kcal", f"{total_calories - (daily_calories_target * 7)} kcal")
        with col2:
            st.metric("Total Protein for the Week", f"{total_protein} g", f"{total_protein - (daily_protein_target * 7)} g")
        st.markdown('</div>', unsafe_allow_html=True)

        # Add charts to visualize daily calorie and protein distribution
        daily_stats = defaultdict(lambda: {'calories': 0, 'protein': 0})
        for day, slots in meal_plan.items():
            for slot, meals in slots.items():
                for meal in meals:
                    food = next(food for food in foods if food['name'] == meal)
                    daily_stats[day]['calories'] += food['calories']
                    daily_stats[day]['protein'] += food['protein']

        df = pd.DataFrame.from_dict(daily_stats, orient='index')

        # Calorie Distribution Chart
        st.subheader("Daily Calorie Distribution")
        fig_calories = px.bar(df, x=df.index, y='calories',
                              labels={'calories': 'Calories', 'index': 'Day'},
                              title='Daily Calorie Distribution')
        fig_calories.add_hline(y=daily_calories_target, line_dash="dash", line_color="red", 
                               annotation_text="Daily Target", annotation_position="bottom right")
        fig_calories.update_layout(height=400)
        st.plotly_chart(fig_calories)

        # Protein Distribution Chart
        st.subheader("Daily Protein Distribution")
        fig_protein = px.bar(df, x=df.index, y='protein',
                             labels={'protein': 'Protein (g)', 'index': 'Day'},
                             title='Daily Protein Distribution')
        fig_protein.add_hline(y=daily_protein_target, line_dash="dash", line_color="green", 
                              annotation_text="Daily Target", annotation_position="bottom right")
        fig_protein.update_layout(height=400)
        st.plotly_chart(fig_protein)

        # Weekly Summary
        st.subheader("Weekly Nutrition Summary")
        weekly_calories = df['calories'].sum()
        weekly_protein = df['protein'].sum()
        weekly_calories_target = daily_calories_target * 7
        weekly_protein_target = daily_protein_target * 7

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Weekly Calories", f"{weekly_calories:.0f} kcal", 
                      f"{weekly_calories - weekly_calories_target:+.0f} kcal")
        with col2:
            st.metric("Total Weekly Protein", f"{weekly_protein:.0f} g", 
                      f"{weekly_protein - weekly_protein_target:+.0f} g")

        # Percentage of target met
        calories_percent = (weekly_calories / weekly_calories_target) * 100
        protein_percent = (weekly_protein / weekly_protein_target) * 100

        st.write(f"You've met {calories_percent:.1f}% of your weekly calorie target.")
        st.write(f"You've met {protein_percent:.1f}% of your weekly protein target.")

        # Prepare CSV data
        csv_data = "Day,Slot,Meal\n"
        for day, slots in meal_plan.items():
            for slot, meals in slots.items():
                for meal in meals:
                    csv_data += f"{day},{slot},{meal}\n"

        # Add download button for CSV
        st.download_button(
            label="Download Meal Plan as CSV",
            data=csv_data,
            file_name='meal_plan.csv',
            mime='text/csv'
        )

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.write("Debug: Meal plan generation failed. Please try again or contact support.")
