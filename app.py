import streamlit as st
import pandas as pd
from reading import load_constants, load_default_inputs
from interpolating import get_thermal_properties
from functions import calculate_simple_distillation
from schemes import draw_distillation_scheme

st.set_page_config(page_title="Простая перегонка", layout="wide")

# Компактные отступы для экранов смартфонов и плавная прокрутка формул
st.markdown("""
<style>
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 1.5rem;
        padding-left: 0.9rem;
        padding-right: 0.9rem;
    }
    .katex-display {
        overflow-x: auto;
        overflow-y: hidden;
        padding-bottom: 4px;
    }
</style>
""", unsafe_allow_html=True)

st.title("Простая перегонка")
st.caption("Обработка данных лабораторной работы (Часть 1)")

consts = load_constants()
defaults = load_default_inputs()

if 'input_expanded' not in st.session_state:
    st.session_state['input_expanded'] = True

# Переключатель формата отображения схемы прямо на главном экране
view_mode = st.radio(
    "Формат схемы:",
    ["Смартфон (вертикальная)", "ПК (широкая)"],
    horizontal=True
)
is_mobile = (view_mode == "Смартфон (вертикальная)")

# Форма ввода на главном экране (вместо скрытого на мобильных sidebar)
with st.expander("Ввод экспериментальных данных", expanded=st.session_state['input_expanded']):
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Потоки и составы**")
        F = st.number_input("Исходная смесь F, кг", 0.01, 50.0, float(defaults.get('F', 2.88)), step=0.1)
        xF = st.number_input("Концентрация xF, масс. доли", 0.0, 1.0, float(defaults.get('xF', 0.12)), step=0.01, format="%.3f")
        xDэ = st.number_input("Дистиллят xDэ, масс. доли", 0.0, 1.0, float(defaults.get('xDэ', 0.60)), step=0.01, format="%.3f")
        xW = st.number_input("Остаток xW, масс. доли", 0.0, 1.0, float(defaults.get('xW', 0.02)), step=0.005, format="%.3f")
        W = st.number_input("Кубовый остаток W, кг", 0.01, 50.0, float(defaults.get('W', 2.40)), step=0.1)
        D = st.number_input("Дистиллят D, кг", 0.01, 50.0, float(defaults.get('D', 0.48)), step=0.05)
        GD = st.number_input("Расход дистиллята GD, кг/с", 0.0001, 1.0, float(defaults.get('GD', 0.00133)), format="%.5f")

    with c2:
        st.markdown("**Температуры и дефлегматор**")
        tнF = st.number_input("Начальная темп. tнF, °C", 0.0, 100.0, float(defaults.get('tнF', 20.0)), step=1.0)
        tкF = st.number_input("Темп. верха колонны tкF, °C", 20.0, 100.0, float(defaults.get('tкF', 78.5)), step=0.5)
        tкW = st.number_input("Темп. кипения остатка tкW, °C", 50.0, 105.0, float(defaults.get('tкW', 98.0)), step=0.5)
        P = st.number_input("Давление в кубе P, кПа", 10.0, 500.0, float(defaults.get('P', 101.3)), step=0.5)
        Gw = st.number_input("Расход воды Gw, кг/с", 0.001, 5.0, float(defaults.get('Gw', 0.15)), step=0.01)
        twDвх = st.number_input("Темп. воды вход twDвх, °C", 0.0, 50.0, float(defaults.get('twDвх', 18.0)), step=0.5)
        twDвых = st.number_input("Темп. воды выход twDвых, °C", 5.0, 90.0, float(defaults.get('twDвых', 32.0)), step=0.5)

    run_btn = st.button("Рассчитать и построить схему", type="primary", use_container_width=True)

if run_btn:
    st.session_state['input_expanded'] = False
    st.rerun()

d = {
    'F': F, 'xF': xF, 'xDэ': xDэ, 'xW': xW,
    'tнF': tнF, 'tкF': tкF, 'tкW': tкW, 'W': W, 'D': D, 'P': P,
    'GD': GD, 'Gw': Gw, 'twDвх': twDвх, 'twDвых': twDвых
}

props = get_thermal_properties(d, consts)
res = calculate_simple_distillation(d, props)

# Компактные метрики (2x2)
m1, m2 = st.columns(2)
m1.metric("Состав xDср", f"{res['x_d_avg']:.4f}", f"Погрешность ε = {res['eps']:.2f}%")
m2.metric("Общая теплота Q", f"{res['Q_sum_kj']:.2f} кДж", f"{res['Q_sum_j']:.0f} Дж | QD = {res['Q_def']:.2f} кВт")

st.divider()

tab_scheme, tab_steps, tab_table = st.tabs([
    "Схема", 
    "Ход расчета", 
    "Таблица 1"
])

with tab_scheme:
    scheme_chart = draw_distillation_scheme(d, res, props, mobile=is_mobile)
    st.altair_chart(scheme_chart, use_container_width=True)

with tab_steps:
    for step in res['steps']:
        st.markdown(step)
        st.markdown("---")

with tab_table:
    summary_df = pd.DataFrame({
        "№": [1, 2, 3, 4],
        "Параметр": [
            "Средняя концентрация дистиллята (расчётная)",
            "Погрешность определения концентрации",
            "Общий расход теплоты на перегонку",
            "Тепловая нагрузка на дефлегматор"
        ],
        "Обозн.": ["xDср", "ε", "Q", "QD"],
        "Ед. изм.": ["масс. доли", "%", "кДж (Дж)", "кВт"],
        "Значение": [
            f"{res['x_d_avg']:.4f}",
            f"{res['eps']:.2f}",
            f"{res['Q_sum_kj']:.2f} ({res['Q_sum_j']:.0f})",
            f"{res['Q_def']:.3f}"
        ]
    })
    st.dataframe(summary_df, use_container_width=True, hide_index=True)
