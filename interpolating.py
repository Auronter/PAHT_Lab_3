import numpy as np

def interp_val(val, d_dict):
    keys = sorted(d_dict.keys())
    vals = [d_dict[k] for k in keys]
    return float(np.interp(val, keys, vals))

def get_thermal_properties(d, consts):
    t_F_middle = (d["tнF"] + d["tкF"]) / 2.0
    t_Def_middle = (d["twDвх"] + d["twDвых"]) / 2.0
    t_F_boiling = interp_val(d["xF"], consts['x_t'])

    return {
        't_F_boiling': t_F_boiling,
        'c_w_need': interp_val(t_F_middle, consts['w_c']),
        'r_w_need': interp_val(d["tкF"], consts['w_r']),
        'c_w_below': interp_val(d["tкW"], consts['w_c']),
        'r_w_below': interp_val(d["tкW"], consts['w_r']),
        'c_w_def': interp_val(t_Def_middle, consts['w_c']),
        'c_e_need': interp_val(t_F_middle, consts['e_c']),
        'r_e_need': interp_val(d["tкF"], consts['e_r']),
        'c_e_below': interp_val(d["tкW"], consts['e_c']),
        'r_e_below': interp_val(d["tкW"], consts['e_r']),
        'c_e_def': interp_val(t_Def_middle, consts['e_c']),
    }
