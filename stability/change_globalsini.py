import numpy as np
import driver

def main():
    
    k = 0           # Spring constant
    NSEG = 20      # Number of segments
    NFIL = 1       # Number of filaments
    y_spacing_const = 1 # Note: this is applied as a spacing of L/y_spacing_const
    x_spacing_const = y_spacing_const # Note: this is applied as a spacing of L/x_spacing_const
    KB1 = 18000
    KB2 = KB1*2
    KT = 18000
    preferred_curvature_angle = 0
    f=400
    ndts=400
    dt = 3.06843105263158/ndts

    d = driver.DRIVER()
    d.change_variables(NSEG, NFIL, f, k, y_spacing_const, x_spacing_const, ndts, dt, KB1, KB2, KT,preferred_curvature_angle)
    simulation_file = d.update_globals_file()


main()