import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col

st.title(f":cup_with_straw: Customize Your Smoothie :cup_with_straw: {st.__version__}")
st.write(
    """Choose the fruits you want in your custom Smoothie!
    """
)

session = get_active_session()
my_dataframe = session.table("smoothies.public.fruit_options")

name_on_order = st.text_input('Name on Smoothie:')
st.write('The name on your smoothie will be:', name_on_order)

# Convertimos a Pandas y luego a lista para el multiselect
pd_df = my_dataframe.to_pandas()
ingredients_list = st.multiselect(
    'Choose up to 5 ingredients:',
    pd_df['FRUIT_NAME'].tolist()
)

if ingredients_list:
    ingredients_string = ''

    for fruit_chosen in ingredients_list:
        ingredients_string += fruit_chosen + ' '

    # 🛠️ CORRECCIÓN: Se especifican las dos columnas y se limpian las comillas con un f-string
    # Asegúrate de que la columna en tu tabla se llame 'name_on_order' o ajústala a su nombre real
    my_insert_stmt = f"""
        INSERT INTO smoothies.public.orders (ingredients, name_on_order)
        VALUES ('{ingredients_string.strip()}', '{name_on_order}')
    """
    
    time_to_insert = st.button('Submit Order')

    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        st.success(f'Your Smoothie is ordered, {name_on_order}!', icon="✅")
