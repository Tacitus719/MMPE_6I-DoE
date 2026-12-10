import numpy as np
import pandas as pd

def generate_ccd_3factors():
    # 3 factors: v_c (cutting speed), f (feed rate), a_p (depth of cut)
    # 2^3 = 8 factorial points
    factorial = np.array([
        [-1, -1, -1],
        [ 1, -1, -1],
        [-1,  1, -1],
        [ 1,  1, -1],
        [-1, -1,  1],
        [ 1, -1,  1],
        [-1,  1,  1],
        [ 1,  1,  1]
    ])
    
    # 6 axial (star) points for 2-block orthogonal CCD: alpha = sqrt(8/3) ≈ 1.633
    # (zodpovedá experimentálnemu plánu zo štúdie Fountas et al.)
    alpha = round(np.sqrt(8 / 3), 3)  # 1.633
    axial = np.array([
        [-alpha, 0, 0],
        [ alpha, 0, 0],
        [0, -alpha, 0],
        [0,  alpha, 0],
        [0, 0, -alpha],
        [0, 0,  alpha]
    ])
    
    # 6 center points (v štúdii rozdelené do 2 blokov: 4 v blok 1 + 2 v blok 2)
    center = np.zeros((6, 3))
    
    # Combine all coded points (20 runs)
    coded = np.vstack([factorial, axial, center])
    
    # Real values mapping (podľa Fountas et al. - Hárok2):
    # v_c: center = 164.85, delta = 23.55 (-1 = 141.3, +1 = 188.4, -alpha = 126.4, +alpha = 203.3)
    # f:   center = 0.125,  delta = 0.075 (-1 = 0.050, +1 = 0.200; teoretické -alpha ≈ 0.003
    #      je v reálnom sústružení prakticky orezané na 0.025 mm/rev, +alpha ≈ 0.247 zaokrúhlené na 0.250)
    # a_p: center = 1.00,   delta = 0.50  (-1 = 0.50,  +1 = 1.50,  -alpha = 0.18,  +alpha = 1.82)
    
    v_c = 164.85 + coded[:, 0] * 23.55
    f   = 0.125  + coded[:, 1] * 0.075
    a_p = 1.00   + coded[:, 2] * 0.50
    
    df = pd.DataFrame({
        'Run': range(1, 21),
        'Type': ['Factorial']*8 + ['Axial']*6 + ['Center']*6,
        'Coded_v_c': coded[:, 0],
        'Coded_f': coded[:, 1],
        'Coded_a_p': coded[:, 2],
        'v_c (m/min)': np.round(v_c, 1),
        'f (mm/rev)': np.round(f, 3),
        'a_p (mm)': np.round(a_p, 2),
        'F_z (N) [Placeholder]': np.nan,
        'R_a (um) [Placeholder]': np.nan
    })
    
    return df

if __name__ == '__main__':
    df = generate_ccd_3factors()
    output_path = 'doe_matrix.csv'
    df.to_csv(output_path, index=False)
    print(f"CCD Matrix successfully generated and saved to {output_path}")
    print(df.to_string())
