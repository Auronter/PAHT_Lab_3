def calculate_simple_distillation(d, p):
    steps = []
    
    # 1. Средний состав дистиллята по материальному балансу
    x_d_avg = (d["F"] * d["xF"] - d["W"] * d["xW"]) / (d["F"] - d["W"]) if (d["F"] - d["W"]) != 0 else 0
    steps.append(
        f"**1. Средний состав дистиллята ($x_{{D\\text{{ср}}}}$):**\n"
        f"$$x_{{D\\text{{ср}}}} = \\frac{{{d['F']} \\cdot {d['xF']:.3f} - {d['W']} \\cdot {d['xW']:.3f}}}{{{d['F']} - {d['W']}}} = {x_d_avg:.4f}\\text{{ масс. доли}}$$"
    )

    # 2. Погрешность определения концентрации
    eps = ((x_d_avg - d["xDэ"]) / x_d_avg * 100) if x_d_avg != 0 else 0
    steps.append(
        f"**2. Погрешность определения концентрации ($\\varepsilon$):**\n"
        f"$$\\varepsilon = \\frac{{{x_d_avg:.4f} - {d['xDэ']:.3f}}}{{{x_d_avg:.4f}}} \\cdot 100\\% = {eps:.2f}\\%$$"
    )

    # 3. Расход теплоты на подогрев исходной смеси Q1
    cp_F = p['c_e_need'] * d["xF"] + p['c_w_need'] * (1 - d["xF"])
    Q1_kj = d["F"] * cp_F * (p['t_F_boiling'] - d["tнF"])
    Q1_j = Q1_kj * 1000
    steps.append(
        f"**3. Расход теплоты на подогрев исходной смеси ($Q_1$):**\n"
        f"$$c_F = {p['c_e_need']:.2f} \\cdot {d['xF']:.3f} + {p['c_w_need']:.2f} \\cdot (1 - {d['xF']:.3f}) = {cp_F:.3f}\\text{{ кДж/(кг·К)}}$$\n"
        f"$$Q_1 = {d['F']} \\cdot {cp_F:.3f} \\cdot ({p['t_F_boiling']:.2f} - {d['tнF']}) = {Q1_kj:.2f}\\text{{ кДж}} = {Q1_j:.0f}\\text{{ Дж}}$$"
    )

    # 4. Расход теплоты на конденсацию дистиллята Q2 (по массе D для получения Дж/кДж)
    r_D = p['r_e_need'] * d["xDэ"] + p['r_w_need'] * (1 - d["xDэ"])
    Q2_kj = d["D"] * r_D
    Q2_j = Q2_kj * 1000
    steps.append(
        f"**4. Расход теплоты на конденсацию дистиллята ($Q_2$):**\n"
        f"$$r_D = {p['r_e_need']:.1f} \\cdot {d['xDэ']:.3f} + {p['r_w_need']:.1f} \\cdot (1 - {d['xDэ']:.3f}) = {r_D:.2f}\\text{{ кДж/кг}}$$\n"
        f"$$Q_2 = {d['D']} \\cdot {r_D:.2f} = {Q2_kj:.2f}\\text{{ кДж}} = {Q2_j:.0f}\\text{{ Дж}}$$"
    )

    # 5. Расход теплоты на нагрев кубового остатка Q3
    cp_W = p['c_e_below'] * d["xW"] + p['c_w_below'] * (1 - d["xW"])
    Q3_kj = d["W"] * cp_W * (d["tкW"] - d["tкF"])
    Q3_j = Q3_kj * 1000
    steps.append(
        f"**5. Расход теплоты на нагрев кубового остатка ($Q_3$):**\n"
        f"$$c_W = {p['c_e_below']:.2f} \\cdot {d['xW']:.3f} + {p['c_w_below']:.2f} \\cdot (1 - {d['xW']:.3f}) = {cp_W:.3f}\\text{{ кДж/(кг·К)}}$$\n"
        f"$$Q_3 = {d['W']} \\cdot {cp_W:.3f} \\cdot ({d['tкW']} - {d['tкF']}) = {Q3_kj:.2f}\\text{{ кДж}} = {Q3_j:.0f}\\text{{ Дж}}$$"
    )

    # 6. Общий расход теплоты Q
    Q_sum_kj = Q1_kj + Q2_kj + Q3_kj
    Q_sum_j = Q1_j + Q2_j + Q3_j
    steps.append(
        f"**6. Общий расход теплоты на перегонку ($Q$):**\n"
        f"$$Q = {Q1_j:.0f} + {Q2_j:.0f} + {Q3_j:.0f} = {Q_sum_j:.0f}\\text{{ Дж}} = {Q_sum_kj:.2f}\\text{{ кДж}}$$"
    )

    # 7. Тепловой баланс дефлегматора QD
    Q_def = d["Gw"] * p['c_w_def'] * (d["twDвых"] - d["twDвх"])
    steps.append(
        f"**7. Тепловой баланс дефлегматора ($Q_D$):**\n"
        f"$$Q_D = {d['Gw']} \\cdot {p['c_w_def']:.2f} \\cdot ({d['twDвых']} - {d['twDвх']}) = {Q_def:.3f}\\text{{ кВт}}$$"
    )

    return {
        'x_d_avg': x_d_avg, 'eps': eps,
        'cp_F': cp_F, 'Q1_kj': Q1_kj, 'Q1_j': Q1_j,
        'r_D': r_D, 'Q2_kj': Q2_kj, 'Q2_j': Q2_j,
        'cp_W': cp_W, 'Q3_kj': Q3_kj, 'Q3_j': Q3_j,
        'Q_sum_kj': Q_sum_kj, 'Q_sum_j': Q_sum_j,
        'Q_def': Q_def, 'steps': steps
    }
