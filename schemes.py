import altair as alt
import pandas as pd

def draw_distillation_scheme(d, res, props, mobile=True):
    if mobile:
        # Вертикальная схема для смартфонов (360 x 680)
        boxes = pd.DataFrame([
            {'name': 'Дефлегматор', 'x1': 15, 'y1': 82, 'x2': 85, 'y2': 95, 'color': '#dbeafe'},
            {'name': 'Царга / Верх колонны', 'x1': 32, 'y1': 42, 'x2': 48, 'y2': 74, 'color': '#f1f5f9'},
            {'name': 'Приемная емкость (ПЕ)', 'x1': 58, 'y1': 42, 'x2': 95, 'y2': 62, 'color': '#dcfce7'},
            {'name': 'Перегонный куб (КИ)', 'x1': 15, 'y1': 12, 'x2': 65, 'y2': 36, 'color': '#e0f2fe'},
        ])

        pipes_data = [
            # Пар вверх из царги в дефлегматор
            {'pipe': 'Пар', 'x': 40, 'y': 74, 'order': 1, 'color': '#ef4444'},
            {'pipe': 'Пар', 'x': 40, 'y': 82, 'order': 2, 'color': '#ef4444'},
            # Конденсат вниз в приемник
            {'pipe': 'Дистиллят', 'x': 75, 'y': 82, 'order': 1, 'color': '#16a34a'},
            {'pipe': 'Дистиллят', 'x': 75, 'y': 62, 'order': 2, 'color': '#16a34a'},
            # Питание F слева в куб
            {'pipe': 'Питание F', 'x': 2, 'y': 28, 'order': 1, 'color': '#0284c7'},
            {'pipe': 'Питание F', 'x': 15, 'y': 28, 'order': 2, 'color': '#0284c7'},
            # Остаток W снизу/справа из куба
            {'pipe': 'Остаток W', 'x': 65, 'y': 18, 'order': 1, 'color': '#d97706'},
            {'pipe': 'Остаток W', 'x': 96, 'y': 18, 'order': 2, 'color': '#d97706'},
            # Вода в дефлегматор
            {'pipe': 'Вода вход', 'x': 98, 'y': 85, 'order': 1, 'color': '#06b6d4'},
            {'pipe': 'Вода вход', 'x': 85, 'y': 85, 'order': 2, 'color': '#06b6d4'},
            {'pipe': 'Вода выход', 'x': 85, 'y': 92, 'order': 1, 'color': '#f97316'},
            {'pipe': 'Вода выход', 'x': 98, 'y': 92, 'order': 2, 'color': '#f97316'},
        ]

        labels_data = [
            {'x': 50, 'y': 88.5, 'text': f"ДЕФЛЕГМАТОР\nQD = {res['Q_def']:.3f} кВт (Gw={d['Gw']} кг/с)", 'size': 11, 'color': '#0f172a'},
            {'x': 92, 'y': 80, 'text': f"вх: {d['twDвх']}°C", 'size': 9.5, 'color': '#0891b2'},
            {'x': 92, 'y': 97, 'text': f"вых: {d['twDвых']}°C", 'size': 9.5, 'color': '#ea580c'},
            {'x': 16, 'y': 58, 'text': f"Пары (верх):\ntкF = {d['tкF']} °C\nP = {d['P']} кПа", 'size': 10.5, 'color': '#b91c1c'},
            {'x': 76.5, 'y': 52, 'text': f"ДИСТИЛЛЯТ\nD = {d['D']} кг\nxDср = {res['x_d_avg']:.3f}\nQ2 = {res['Q2_kj']:.1f} кДж", 'size': 10.5, 'color': '#0f172a'},
            {'x': 40, 'y': 24, 'text': f"ПЕРЕГОННЫЙ КУБ\ntкип = {props['t_F_boiling']:.1f}°C | tкW = {d['tкW']}°C\nQ1 = {res['Q1_kj']:.1f} кДж\nQ3 = {res['Q3_kj']:.1f} кДж", 'size': 10.5, 'color': '#0f172a'},
            {'x': 8, 'y': 35, 'text': f"F={d['F']} кг\nxF={d['xF']:.2f}", 'size': 10, 'color': '#0369a1'},
            {'x': 81, 'y': 24, 'text': f"Остаток W:\n{d['W']} кг (xW={d['xW']:.2f})", 'size': 10, 'color': '#b45309'},
            {'x': 50, 'y': 4, 'text': f"ИТОГО: Q = {res['Q_sum_kj']:.2f} кДж ({res['Q_sum_j']:.0f} Дж)\nПогрешность ε = {res['eps']:.2f}%", 'size': 11, 'color': '#0f172a'},
        ]

        width, height = 360, 660
        title = "Схема установки (мобильный вид)"
        domain_x = [0, 102]
    else:
        # Широкая схема для ПК (780 x 500)
        boxes = pd.DataFrame([
            {'name': 'Перегонный куб (КИ)', 'x1': 30, 'y1': 8, 'x2': 60, 'y2': 32, 'color': '#e0f2fe'},
            {'name': 'Царга / Верх колонны', 'x1': 41, 'y1': 32, 'x2': 49, 'y2': 72, 'color': '#f1f5f9'},
            {'name': 'Дефлегматор / Холодильник', 'x1': 60, 'y1': 74, 'x2': 86, 'y2': 88, 'color': '#dbeafe'},
            {'name': 'Приемная емкость (ПЕ)', 'x1': 72, 'y1': 35, 'x2': 92, 'y2': 52, 'color': '#dcfce7'},
        ])

        pipes_data = [
            {'pipe': 'Питание F', 'x': 10, 'y': 24, 'order': 1, 'color': '#0284c7'},
            {'pipe': 'Питание F', 'x': 30, 'y': 24, 'order': 2, 'color': '#0284c7'},
            {'pipe': 'Пар', 'x': 45, 'y': 72, 'order': 1, 'color': '#ef4444'},
            {'pipe': 'Пар', 'x': 45, 'y': 81, 'order': 2, 'color': '#ef4444'},
            {'pipe': 'Пар', 'x': 60, 'y': 81, 'order': 3, 'color': '#ef4444'},
            {'pipe': 'Дистиллят', 'x': 82, 'y': 74, 'order': 1, 'color': '#16a34a'},
            {'pipe': 'Дистиллят', 'x': 82, 'y': 52, 'order': 2, 'color': '#16a34a'},
            {'pipe': 'Остаток W', 'x': 30, 'y': 12, 'order': 1, 'color': '#d97706'},
            {'pipe': 'Остаток W', 'x': 10, 'y': 12, 'order': 2, 'color': '#d97706'},
            {'pipe': 'Вода вход', 'x': 98, 'y': 77, 'order': 1, 'color': '#06b6d4'},
            {'pipe': 'Вода вход', 'x': 86, 'y': 77, 'order': 2, 'color': '#06b6d4'},
            {'pipe': 'Вода выход', 'x': 86, 'y': 85, 'order': 1, 'color': '#f97316'},
            {'pipe': 'Вода выход', 'x': 98, 'y': 85, 'order': 2, 'color': '#f97316'},
        ]

        labels_data = [
            {'x': 45, 'y': 20, 'text': f"ПЕРЕГОННЫЙ КУБ\ntкип(F) = {props['t_F_boiling']:.1f} °C | tкW = {d['tкW']} °C\nQ1 = {res['Q1_kj']:.1f} кДж (подогрев)\nQ3 = {res['Q3_kj']:.1f} кДж (догрев остатка)", 'size': 10.5, 'color': '#0f172a'},
            {'x': 45, 'y': 52, 'text': f"Пары\ntкF = {d['tкF']} °C\nP = {d['P']} кПа", 'size': 10, 'color': '#b91c1c'},
            {'x': 73, 'y': 81, 'text': f"ДЕФЛЕГМАТОР\nQD = {res['Q_def']:.3f} кВт", 'size': 11, 'color': '#0f172a'},
            {'x': 82, 'y': 43.5, 'text': f"ДИСТИЛЛЯТ (ПЕ)\nD = {d['D']} кг | GD = {d['GD']} кг/с\nxDэ = {d['xDэ']:.3f} | xDср = {res['x_d_avg']:.3f}\nQ2 = {res['Q2_kj']:.1f} кДж (rD = {res['r_D']:.1f} кДж/кг)", 'size': 10, 'color': '#0f172a'},
            {'x': 16, 'y': 30, 'text': f"Исходная смесь:\nF = {d['F']} кг | xF = {d['xF']:.3f}\ntнF = {d['tнF']} °C", 'size': 10, 'color': '#0369a1'},
            {'x': 16, 'y': 6, 'text': f"Кубовый остаток:\nW = {d['W']} кг | xW = {d['xW']:.3f}", 'size': 10, 'color': '#b45309'},
            {'x': 94, 'y': 73, 'text': f"Вход: {d['twDвх']} °C", 'size': 9.5, 'color': '#0891b2'},
            {'x': 94, 'y': 89, 'text': f"Выход: {d['twDвых']} °C (Gw={d['Gw']} кг/с)", 'size': 9.5, 'color': '#ea580c'},
            {'x': 52, 'y': 2, 'text': f"ИТОГО: Общий расход теплоты Q = {res['Q_sum_kj']:.2f} кДж ({res['Q_sum_j']:.0f} Дж) | Погрешность ε = {res['eps']:.2f}%", 'size': 11, 'color': '#0f172a'},
        ]

        width, height = 780, 500
        title = "Упрощенная схема установки простой перегонки с расчетными параметрами"
        domain_x = [0, 105]

    rects = alt.Chart(boxes).mark_rect(stroke='#334155', strokeWidth=2, cornerRadius=5).encode(
        x=alt.X('x1:Q', scale=alt.Scale(domain=domain_x), axis=None),
        x2='x2:Q',
        y=alt.Y('y1:Q', scale=alt.Scale(domain=[0, 100]), axis=None),
        y2='y2:Q',
        color=alt.Color('color:N', scale=None),
        tooltip=['name:N']
    )

    lines = alt.Chart(pd.DataFrame(pipes_data)).mark_line(strokeWidth=2.5).encode(
        x='x:Q',
        y='y:Q',
        detail='pipe:N',
        order='order:O',
        color=alt.Color('color:N', scale=None)
    )

    text = alt.Chart(pd.DataFrame(labels_data)).mark_text(
        align='center',
        baseline='middle',
        fontWeight='bold',
        lineBreak='\n'
    ).encode(
        x='x:Q',
        y='y:Q',
        text='text:N',
        size=alt.Size('size:Q', scale=None),
        color=alt.Color('color:N', scale=None)
    )

    return (rects + lines + text).properties(
        width=width,
        height=height,
        title=title
    ).configure_view(strokeWidth=0)
