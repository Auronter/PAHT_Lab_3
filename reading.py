import pandas as pd
import streamlit as st

@st.cache_data
def load_constants():
    water = pd.read_csv('Data/Constants/water.csv')
    w_c = dict(zip(water['Температура (C)'], water['Теплоемкость (кДж/(кг*К))']))
    w_r = dict(zip(water['Температура (C)'], water['r (кДж/кг)']))

    ethanol = pd.read_csv('Data/Constants/ethanol.csv')
    e_c = dict(zip(ethanol['t, °C'], ethanol['c, кДж/(кг·К)']))
    e_r = dict(zip(ethanol['t, °C'], ethanol['r, кДж/кг']))

    bin_df = pd.read_csv('Data/Constants/bin.csv')
    x_mass = bin_df['Содержание спирта в жидкой фазе, % массовый'] / 100.0
    t_b = bin_df['Температура кипения, °C']
    x_t = dict(zip(x_mass, t_b))

    return {
        'w_c': w_c, 'w_r': w_r,
        'e_c': e_c, 'e_r': e_r,
        'x_t': x_t
    }

def load_default_inputs():
    data = pd.read_csv('Data/data.csv')
    return dict(zip(data['Char'], data['Value']))
