# Import python packages
import streamlit as st
from snowflake.snowpark.functions import col

# Title
st.title(f"Customize Your Smoothie! 🥤 {st.__version__}")

# Input
name_on_order = st.text_input('Name on smoothie:')
st.write('The name on your smoothie will be:', name_on_order)

# Snowflake connection
cnx = st.connection("snowflake")
session = cnx.session()

# Load fruits
my_dataframe = session.table("smoothies.public.fruit_options").select(col('Fruit_Name'))
fruit_list = [row["FRUIT_NAME"] for row in my_dataframe.collect()]

# Multiselect with limit
ingredients_list = st.multiselect(
    'choose up to 5 ingredients:',
    fruit_list,
    max_selections=5
)

# Show selections
if ingredients_list:
    st.write(ingredients_list)

# Submit button (OUTSIDE condition)
time_to_insert = st.button('Submit Order')

if time_to_insert:

    if not name_on_order:
        st.warning("⚠️ Please enter your name")

    elif not ingredients_list:
        st.warning("⚠️ Please select at least one ingredient")

    else:
        # Clean string creation
        ingredients_string = ', '.join(ingredients_list)

        # ✅ SAFE SQL (no string concat)
        insert_sql = """
            INSERT INTO smoothies.public.orders (ingredients, name_on_order)
            VALUES (?, ?)
        """
    import requests  
smoothiefroot_response = requests.get("[https://my.smoothiefroot.com/api/fruit/watermelon](https://my.smoothiefroot.com/api/fruit/watermelon)")  
st.text(smoothiefroot_response)

        session.sql(insert_sql, params=[ingredients_string, name_on_order]).collect()

        st.success('✅ Your Smoothie is ordered!')
