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
    
    # 6 axial (star) points for alpha = 2^(3/4) = 1.682
    alpha = 1.682
    axial = np.array([
        [-alpha, 0, 0],
        [ alpha, 0, 0],
        [0, -alpha, 0],
        [0,  alpha, 0],
        [0, 0, -alpha],
        [0, 0,  alpha]
    ])
    
    # 6 center points
    center = np.zeros((6, 3))
    
    # Combine all coded points (20 runs)
    coded = np.vstack([factorial, axial, center])
    
    # Real values mapping:
    # v_c: center = 165.0, delta = 15.0 (so -1 = 150, +1 = 180, -alpha = 141.3, +alpha = 188.4)
    # f:   center = 0.12,  delta = 0.04 (so -1 = 0.08, +1 = 0.16, -alpha = 0.05, +alpha = 0.20)
    # a_p: center = 1.00,  delta = 0.35 (so -1 = 0.65, +1 = 1.35, -alpha = 0.50, +alpha = 1.50)
    
    v_c = 165.0 + coded[:, 0] * (15.0 / 1.0) # note: delta between 0 and +1 is 15
    f   = 0.12  + coded[:, 1] * (0.04 / 1.0)
    a_p = 1.00  + coded[:, 2] * (0.35 / 1.0)
    
    df = pd.DataFrame({
        'Run': range(1, 21),
        'Type': ['Factorial']*8 + ['Axial']*6 + ['Center']*6,
        'Coded_v_c': coded[:, 0],
        'Coded_f': coded[:, 1],
        'Coded_a_p': coded[:, 2],
        'v_c (m/min)': np.round(v_c, 2),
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
