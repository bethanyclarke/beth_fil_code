import configparser
import os
import math

class DRIVER:

    def __init__(self):
        self.globals_name = '../filament/input/globals.ini' # name and directory!
        self.dir = "data/JFNK_and_stability/"
        self.cufcm_config_filename = "input/simulation_info_cilia"
        self.pars_list = {
                     "nblob": [],
                     "nseg": [],
                     "nfil": [],
                     "follower_force_nondim": [],
                     "spring_const": [],
                     "seeding_y_spacing_const": [],
                     "seeding_x_spacing_const": [],
                     "ndts": [],
                     "dt": [],
                     "KB1": [],
                     "KB2": [],
                     "KT": [],
                     "preferred_curvature_angle": [],
                     "nx": [],
                     "ny": [],
                     "nz": [],
                     "boxsize": [],
                     "blob_x_spacing": [],
                     "blob_y_spacing": [],
                     "blob_x_grid_dim": []}
        
    def create_ini(self):
        ini = configparser.ConfigParser()
        ini.add_section('Parameters')
        ini.add_section('Filenames')
        with open(self.globals_name, 'w') as configfile:
            ini.write(configfile, space_around_delimiters=False)

    def write_ini(self, section, variable, value):
        ini = configparser.ConfigParser()
        ini.read(self.globals_name)

        ini.set(section, variable, f'{value}')

        # Save the changes back to the file
        with open(self.globals_name, 'w') as configfile:
            ini.write(configfile, space_around_delimiters=False)

    def change_variables(self, nblob, nseg, nfil, f, k, y_spacing_const, x_spacing_const, ndts, dt, KB1, KB2, KT, preferred_curvature_angle, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):
        self.pars_list["nblob"].append(nblob)
        self.pars_list["nseg"].append(nseg)
        self.pars_list["nfil"].append(nfil)
        self.pars_list["follower_force_nondim"].append(f)
        self.pars_list["spring_const"].append(k)
        self.pars_list["seeding_y_spacing_const"].append(y_spacing_const)
        self.pars_list["seeding_x_spacing_const"].append(x_spacing_const)
        self.pars_list["ndts"].append(ndts)
        self.pars_list["dt"].append(dt)
        self.pars_list["KB1"].append(KB1)
        self.pars_list["KB2"].append(KB2)
        self.pars_list["KT"].append(KT)
        self.pars_list["preferred_curvature_angle"].append(preferred_curvature_angle)
        self.pars_list["nx"].append(nx)
        self.pars_list["ny"].append(ny)
        self.pars_list["nz"].append(nz)
        self.pars_list["boxsize"].append(boxsize)
        self.pars_list["blob_x_spacing"].append(blob_x_spacing)
        self.pars_list["blob_y_spacing"].append(blob_y_spacing)
        self.pars_list["blob_x_grid_dim"].append(blob_x_grid_dim)

    def update_globals_file(self):
        self.create_ini()

        beta = self.pars_list['KB2'][0]/self.pars_list['KB1'][0]
        # Iterate through the sim list and write to .ini file and execute
        for key, value in self.pars_list.items():
            self.write_ini("Parameters", key, float(self.pars_list[key][0]))
        simulation_file = f"FFTip_{self.pars_list['nfil'][0]:.0f}fil_{self.pars_list['nseg'][0]:.0f}seg_{self.pars_list['follower_force_nondim'][0]:.2f}f_{self.pars_list['preferred_curvature_angle'][0]:.2f}angle_{beta:.2f}beta__{self.pars_list['nx'][0]:.0f}nx_{self.pars_list['ny'][0]:.0f}ny_{self.pars_list['nz'][0]:.0f}nz_{self.pars_list['boxsize'][0]:.0f}boxsize_{self.pars_list['nblob'][0]:.0f}blobs"
        
        self.write_ini("Filenames", "simulation_file", simulation_file)
        self.write_ini("Filenames", "simulation_dir", self.dir)
        self.write_ini("Filenames", "cufcm_config_file_name",self.cufcm_config_filename)

        return simulation_file

    def run(self):
        self.update_globals_file()

        os.chdir('../filament')
        command = "./run_cilia_sim.sh"
        
        os.system(command)