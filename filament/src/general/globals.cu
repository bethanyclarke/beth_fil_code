#include "config.hpp"
#include "globals.hpp"
#include <string>

// Global variables (CPU) first definition

// Values here are not meaningful.
int NBLOB = 100;
int NSEG = 1;
int NFIL = 2;
double DIMENSIONLESS_FORCE = 10;
double NEXIN_SPRING_CONSTANT = 1000;
double FIL_LATTICE_Y_SPACING = 2.2*NSEG;
double FIL_LATTICE_X_SPACING = 2.2*NSEG; 
int TOTAL_TIME_STEPS = 1;
double DT = 1;
double KB1 = 18000;
double KB2 = 18000;
double KT = 18000;
int NTOTAL = (NFIL_d*NSEG);
double PREFERRED_CURVATURE_ANGLE = 0;
double FOLLOWER_FORCE = (DIMENSIONLESS_FORCE*KB1/(DL*DL*NSEG*NSEG));
double BLOB_X_SPACING = 2.2*NSEG;
double BLOB_Y_SPACING = 2.2*NSEG;
int BLOB_X_GRID_DIM = NSEG;
std::string SIMULATION_DIR = "data/";
std::string SIMULATION_FILE = "cilia";

// Derived
std::string SIMULATION_NAME = SIMULATION_DIR+SIMULATION_FILE;
std::string SIMULATION_CONFIG_NAME = SIMULATION_NAME + ".par";
std::string SIMULATION_BACKUP_NAME = SIMULATION_NAME + ".backup";
std::string SIMULATION_LIEALGEBRA_CONFIGURATION_NAME = SIMULATION_NAME + "_liealgebra_configuration.dat";
std::string SIMULATION_BODY_STATE_NAME = SIMULATION_NAME + "_body_states.dat"; // Blob states are recoverable from body states.
std::string SIMULATION_SEG_STATE_NAME = SIMULATION_NAME + "_seg_states.dat";
std::string SIMULATION_BODY_VEL_NAME = SIMULATION_NAME + "_body_vels.dat"; // Blob velocities are recoverable from body velocities.
std::string SIMULATION_SEG_VEL_NAME = SIMULATION_NAME + "_seg_vels.dat";
std::string SIMULATION_BLOB_FORCES_NAME = SIMULATION_NAME + "_blob_forces.dat"; // Body forces are recoverable from blob forces.
std::string SIMULATION_SEG_FORCES_NAME = SIMULATION_NAME + "_seg_forces.dat";

// Reading file names
std::string CUFCM_CONFIG_FILE_NAME = "input/simulation_info_cilia";