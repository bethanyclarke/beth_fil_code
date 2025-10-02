// config.hpp
#include <string>

// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
// Include guard
#ifndef MY_CONFIG_HEADER_INCLUDED
#define MY_CONFIG_HEADER_INCLUDED

//#define SIMULATION_NAME "test"//"square_test_k1000_diagonalsprings_f120"//"FFLength_Np_60_f_5_k_1000_beta_8"//"square_test"//"FFLength_Np_20_f_20_k_1000_beta_8_2D"
extern std::string SIMULATION_DIR;
extern std::string SIMULATION_FILE;
extern std::string SIMULATION_NAME;

extern std::string SIMULATION_CONFIG_NAME;
extern std::string SIMULATION_BACKUP_NAME;
extern std::string SIMULATION_LIEALGEBRA_CONFIGURATION_NAME;
extern std::string SIMULATION_BODY_STATE_NAME; // Blob states are recoverable from body states.
extern std::string SIMULATION_SEG_STATE_NAME;
extern std::string SIMULATION_BODY_VEL_NAME; // Blob velocities are recoverable from body velocities.
extern std::string SIMULATION_SEG_VEL_NAME;
extern std::string SIMULATION_BLOB_FORCES_NAME; // Body forces are recoverable from blob forces.
extern std::string SIMULATION_SEG_FORCES_NAME;

extern std::string CUFCM_CONFIG_FILE_NAME;

#if MOBILITY_TYPE==4
  #define CUFCM_CONFIG_FILE_NAME "input/simulation_info_cilia"
#endif


#define FIL_USE_DOUBLE_PRECISION true // Note: only true implemented in this code


#if FIL_USE_DOUBLE_PRECISION
    typedef long Integer;
    #define myfil_sqrt sqrt
    #define myfil_rint rint
    #define myfil_exp exp
    #define myfil_floor floor
    #define myfil_ceil ceil
    #define myfil_fmod fmod
    #define myfil_getrf_ dgetrf_
    #define myfil_getri_ dgetri_
    #define myfil_gemm_ dgemm_
    #define myfil_cos cos
    #define myfil_sin sin
    #define OUTPUT_DIGIT 15
#else
    typedef int Integer;
    #define myfil_sqrt sqrtf
    #define myfil_rint rintf
    #define myfil_exp expf
    #define myfil_floor floorf
    #define myfil_ceil ceilf
    #define myfil_fmod fmodf
    #define myfil_getrf_ sgetrf_
    #define myfil_getri_ sgetri_
    #define myfil_gemm_ sgemm_
    #define myfil_cos cosf
    #define myfil_sin sinf
    #define OUTPUT_DIGIT 7
#endif


// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
// Simulation type
// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#define SIM_TYPE 1
// Valid options:
// 0 = Initial value problem
// 1 = JFNK or stability analysis. This option ensures the filaments have no initial perturbations, and their initial configuration is defined by the Lie alegbra file.
// 2 = Initial value problem, prescribing initial conditions (e.g. for calculating bending energy of solutions obtained via JFNK).

#define CILIA_TYPE 0
// Valid options:
// 0 = Instability-driven cilia. This choice has some sub-types (see below).
// 1 = Geometrically-switching cilia (partially implemented)
// 2 = Constant base rotation (partially implemented)
// 3 = Cilia follow a prescribed sequence of shapes. This choice has some sub-types (see below).
// 4 = Squirmer-type simulation; i.e. there aren't actually any filaments/cilia. The slip velocity can be set in the mobility solver.
// 5 = Axonemal microtubules; PARTIALLY IMPLEMENTED (only for Nf=2)
// 6 = Distributed follower force-driven cilia.
// 7 = 2D Chakrabarti model

#if SIM_TYPE == 0

  #if (CILIA_TYPE==0) || (CILIA_TYPE==5) || (CILIA_TYPE==6) || (CILIA_TYPE==7)

    #define CILIA_IC_TYPE 3
    // Valid options:
    // 0 = All cilia have identical planar perturbations, (x,z)-plane.
    // 1 = All cilia have identical out-of-plane perturbations.
    // 2 = Cilia have random planar perturbations, random plane.
    // 3 = Cilia have random out-of-plane perturbations.
    // 4 = Cilia have no perturbations.

  #elif CILIA_TYPE==3

    #define SHAPE_SEQUENCE 1
    // Valid options:
    // 0 = 'Build-a-beat'. This choice has some parameters to set (see below).
    // 1 = The 'Fulford and Blake' beat pattern for mammalian airway cilia. See the data-fitting description in  "A model for the micro-structure in ciliated organisms", Blake (1972).
    // 2 = Coral larvae beat pattern. Data fitting done by me, in the same way as Blake (1972).

    #if SHAPE_SEQUENCE==0

      #define SCALED_BEAT_AMPLITUDE 1.99 // A value in (0,2), giving the beat amplitude in units of filament length.
      #define RECOVERY_STROKE_WINDOW_LENGTH (1.0/12.0) // A value in (0,1), giving the fraction of the beat cycle over which a given point on the filament completes its recovery-stroke tangent angle change.
      #define EFFECTIVE_STROKE_LENGTH 0.75 // A value in (0,1), giving the fraction of the cycle spent in the effective stroke.
      // N.B. We must have RECOVERY_STROKE_WINDOW_LENGTH + EFFECTIVE_STROKE_LENGTH < 1
      #define ZERO_VELOCITY_AVOIDANCE_LENGTH 0.05 // A value in (0,1), giving the maximum fraction of the cycle by which we shift the tangent angle curve to ensure the velocity cannot be zero everywhere along the filament at once.

    #endif

    #define DYNAMIC_PHASE_EVOLUTION true
    // If true, cilia phase speeds are solved for as part of the dynamics. Note that this requires having run a reference simulation with WRITE_GENERALISED_FORCES=true previously.
    // If false, phase_dot = omega0 is constant for each cilium.

    #define DYNAMIC_SHAPE_ROTATION true
    // If true, the vertical in the cilia reference configuration can rotate with respect to the surface normal.
    // Essentially, the cilia can 'tip backwards or forwards' in their beat planes.
    // If false, no such rotation ever occurs.

    #if DYNAMIC_SHAPE_ROTATION

      #define TORSIONAL_SPRING_MAGNITUDE_FACTOR 2.0 // Pre-multiplies the mean generalised driving force magnitude to give the spring constant that resists rigid-body rotations of the shape.

    #endif

    #define WRITE_GENERALISED_FORCES true
    // If true, this simulation will save its generalised forces to file for use as the reference values.
    // It will also generate reference s-values for shape sequences which don't result in inextensible filaments.
    // NOTE: This will overwrite any existing reference files unless their names have been changed.

    #define CILIA_IC_TYPE 0
    // Valid options:
    // 0 = All cilia start in-phase with phase 0.
    // 1 = Cilia start with a (uniformly) random initial phase.
    // 2 = A metachronal wave (MCW). Its wavelength and direction are defined below.

    #if CILIA_IC_TYPE==2

      #define CILIA_MCW_WAVELENGTH FIL_LENGTH

      // This angle is measured anti-clockwise from the positive beat-wise reference-coordinate direction. Exactly which stroke this equates to will depend on the specific beat used.
      // Note: Only the sign of this angle is considered on spherical surfaces, where the nature of the seeding means we do not control the beat-wise displacements
      // and hence we only allow the wave to travel azimuthally. Positive values will have the wave propagate in the direction of increasing azimuthal angle.
      #define CILIA_MCW_ANGLE (0.5*PI)

    #endif

  #endif  

  #define SAVES_PER_PERIOD 10//20
  #define TOL 1e-4 // Tolerance to be reached by the Broyden's method solve.

#elif SIM_TYPE == 1

  #define CILIA_IC_TYPE 4

  #define SAVES_PER_PERIOD 100//20

  #define TOL 1e-6 // Tolerance to be reached by the Broyden's method solve.

#elif SIM_TYPE == 2

  #define CILIA_IC_TYPE 4

  #define SAVES_PER_PERIOD 100

  #define TOL 1e-8 // Tolerance to be reached by the Broyden's method solve.

#endif

#define BODY_OR_SURFACE_TYPE 5
// Valid options:
// 0 = An infinite plane wall at z = 0. This choice has some sub-types (see below).
// 1 = Deformed planes with 2 principal curvatures (partially implemented)
// 2 = Surface-of-revolution bodies. This choice has some sub-types (see below).
// 3 = Toroidal bodies (partially implemented)
// 4 = Free space (partially implemented)
// 5 = Rigid wall (not implemented for prescribed cilia or geometric cilia)

#define BASE_HEIGHT_ABOVE_SURFACE DL//(0.5*DL)

#if BODY_OR_SURFACE_TYPE==0 || BODY_OR_SURFACE_TYPE==4

  #define SEEDING_TYPE 0
  // Valid options:
  // 0 = Filaments are placed on a rectangular grid.
  // 1 = Filaments are placed on a hexagonal grid.
  // 2 = Filaments are placed in axonemal shape, following [Woodhams 2022] - ONLY IMPLEMENTED FOR NFIL=7. For NFIL = 1, 2, 4, use option 0 
  // 3 = Filaments are placed on a rectangular grid compatable with cuFCM.
  // 4 = Filaments are placed on a lattice compatable with cuFCM.

  // Define one lattice size and leave the other blank to have it automatically calculated to fit the number of filaments.
  // Leave both blank to have the code attempt to make a regular lattice.
  // If values are given for both, the code will use FIL_LATTICE_X_NUM and re-calculate FIL_LATTICE_Y_NUM.
  #define FIL_LATTICE_X_NUM 1
  #define FIL_LATTICE_Y_NUM
  //#define FIL_LATTICE_Y_SPACING FIL_LENGTH/5//5 // FIL_LENGTH/100 //(1.8*FIL_LENGTH) // For prescribed-shape cilia, this is the beat-wise separation.
  //#define FIL_LATTICE_X_SPACING FIL_LENGTH/5//5// (2.0*DL) // Leave blank for a regular grid (i.e. squares or regular hexagons (as appropriate) based on FIL_LATTICE_Y_SPACING).

#elif BODY_OR_SURFACE_TYPE==2

  #define SEEDING_TYPE 0
  // Valid options:
  // 0 = Filaments are evenly distributed over the surface.
  // 1 = Filaments are seeded in an equatorial band.
  // 2 = Platynereis-style seeding. Most filament are in an equatorial band but some form a small ring at the rear of the swimmer.

  #define GENERATRIX_FILE_NAME "input/sphere"
  // The code will search for a file called GENERATRIX_FILE_NAME.fourier_modes
  // The first entry in this file should be a positive integer N, which is the number of Fourier modes used to describe the surface's generatrix.
  // The remaining 2N entries are the Fourier coefficients, in (cos_coeff, sin_coeff) pairs for each mode in turn.
  // Note that this will only work for convex surfaces which contain the body centre in their interior.
  // Note that it also assumes the surface is centred at the origin and that it has unit length parallel to the rotation axis for the revolution
  // of the surface. The script format_shape_fourier_modes.m can be used to ensure this is true.

#elif BODY_OR_SURFACE_TYPE==5

  #define SEEDING_TYPE 0
  // Valid options:
  // 0 = Filaments are placed on a rectangular grid. 
  // 1 = Filaments are plance on a hexagonal grid.

  #define FIL_LATTICE_X_NUM 1 // Number of filaments in the x-direction
  #define FIL_LATTICE_Y_NUM

#endif

// Define whether the motion of the rigid bodies is imposed or allowed to evolve dynamically.
#define BODY_CONDITIONS 2
// Valid options:
// 0 = body has zero translational and rotational velocities (V=0, \Omega = 0) - previously called "PRESCRIBED_BODY_VELOCITIES"
// 1 = body is force-free and torque-free (F=0, T=0) - previously if !PRESCRIBED_BODY_VELOCITIES
// 2 = body is force-free (F=0) and cannot rotate (\Omega=0) // NOT IMPLEMENTED FOR PRESCRIBED_CILIA OR IF !USE_BROYDEN_FOR_EVERYTHING


#define MOBILITY_TYPE 4
// Valid options:
// 0 = Basic Stokes drag. No hydrodynamic interactions between particles.
// 1 = Rotne-Prager-Yamakawa (RPY) mobility matrices (with the corrections due to Swan and Brady if an infinite plane wall is selected).
// 2 = Weakly-coupled-filaments RPY mobility. Intra-filament hydrodynamics are as in option 1, but we use an approximation for inter-filament interactions.
// 3 = The Force Coupling Method (FCM). Implemented using the UAMMD library (https://github.com/RaulPPelaez/UAMMD).
// 4 = cuFCM

#if SIM_TYPE == 0

  #define INITIAL_CONDITIONS_TYPE 0
  // Valid options:
  // 0 = Default
  // 1 = Resume from backup file (only really valid if we ensure DT is the same etc., but this is NOT checked automatically)
  // 2 = Fresh start from backup file (i.e. uses saved state but resets t=0. Use for hold-then-release style simulations)
  // 3 = Prescribe a non-trivial initial condition - requires an input file detailing the Lie algebra which generates the quaternions.

#elif SIM_TYPE == 1 || SIM_TYPE == 2

  #define INITIAL_CONDITIONS_TYPE 3
  #define INITIAL_LIEALGEBRA_FILE_NAME "input_liealgebra_configuration" // SIMULATION_NAME or "a_different_sim_name" 

#endif


#define INITIAL_CONDITIONS_FILE_NAME SIMULATION_NAME // SIMULATION_NAME or "a_different_sim_name"
// N.B. Simulations using GMRES can resume/start using backup files from Broyden-only simulations, but the opposite is not true.
// N.B. For options 0 and 2, whilst the simulation state will be fresh, all saved data will still be appended to any data from a previous simulation of the same name.

// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
// Physical parameters
// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
extern int NFIL; // The number of filaments attached to the rigid body/surface in each swimmer.
extern int NSEG; // The number of segments comprising each filament.
extern int NBLOB; // The number of blobs to use as surface elements in each rigid body.
extern double DIMENSIONLESS_FORCE;
extern double FOLLOWER_FORCE;
extern double NEXIN_SPRING_CONSTANT;
extern double FIL_LATTICE_Y_SPACING;
extern double FIL_LATTICE_X_SPACING;
extern int TOTAL_TIME_STEPS; // Total number of time-steps in the simulation.
extern double DT;
extern int NTOTAL;
extern double KB1; // Bending modulus in x-direction (about \hat{\mu}).
extern double KB2; // Bending modulus in y-direction (about \hat{\nu}).
extern double KT; // Twist modulus.
extern double PREFERRED_CURVATURE_ANGLE;
extern double BLOB_X_SPACING; // Spacing of blobs comprising rigid body in x-direction
extern double BLOB_Y_SPACING; // Spacing of blobs comprising rigid body in y-direction
extern int BLOB_X_GRID_DIM; // Number of blobs comprising rigid body in x-direction


#define NSWIM 1 // The number of swimmers.
// #define NBLOB 100 

#define MU 1.0 // Fluid viscosity.

#define RSEG 1.0 // Segment radius.
#define DL (2.2*RSEG) // Inter-segment distance.
#define RBLOB RSEG //0.7184 //1.4 // Surface blob radius.

#if CILIA_TYPE==1

  #define DRIVING_TORQUE_MAGNITUDE_RATIO 3.0 // How much stronger is the driving torque in the fast stroke than in the slow
  #define DEFAULT_BASE_TORQUE_MAGNITUDE (0.1*KB1) // Driving torque magnitude in the fast stroke
  #define CRITICAL_ANGLE (0.4*PI) // The angle at which the cilia changes stroke

#elif CILIA_TYPE==2

  #define BASE_ROTATION_RATE 0.1

#endif

#if BODY_OR_SURFACE_TYPE==2 || BODY_OR_SURFACE_TYPE==5 // Surface-of-revolution

  #define AXIS_DIR_BODY_LENGTH (0.6496*2.0*FIL_LENGTH) // The length of the body parallel to the axis of rotation for the surface of revolution.

#endif

// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
// Computational parameters
// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


// Threads per block for kernel execution. Should be a multiple of 32, the warp size.
#define THREADS_PER_BLOCK 64

// This factor avoids over-adjusting during the Broyden's iterations.
// Setting it to 1 will give standard behaviour, and values smaller than 1 should help with convergence problems by having Broyden's method do more of the heavy lifting.
// Choosing 0.4 seems to work well when using GMRES, whilst 0.1 appears to be a good choice for a "Broyden's only" simulation.
#define JACOBIAN_CONFIDENCE_FACTOR 0.1//0.4

#define MAX_BROYDEN_ITER 600 // Maximum number of Broyden's method iterations per time-step.
// #define TOL 1e-8 // Tolerance to be reached by the Broyden's method solve.

#define SOLVER_TYPE 0
// Valid options:
// 0: Use Broyden's method for absolutely everything. When there is a rigid body with forces (and velocities if they're not prescribed) to solve for,
//    the associated linear system is embedded in the wider Broyden's solve, rather than being solved for the current iterate at each iteration.
// 1: Use GMRES to solve the linear system at each iteration of Broyden's method.

#if SOLVER_TYPE==1

  #define MAX_LINEAR_SYSTEM_ITER 350 // Maximum number of iterations used to solve the linear system in each mobility solve.
  #define LINEAR_SYSTEM_TOL 1e-10 // Relative tolerance in the linear system solves.

  // GMRES preconditioner type.
  // Uses left preconditioning if set to false; if you don't want a preconditioner,
  // simply write "return in;" at the start of rpy_mobility_solver::apply_preconditioner(...) and it should be optimised away.
  // Right preconditioning seems to result in fewer GMRES iterations and also means that the error in GMRES
  // is the same as the error in the original system we want to solve, so this is the default option.
  // This ought to be checked whenever the preconditioner is changed though.
  #define USE_RIGHT_PRECON true

#endif

#define NUM_EULER_STEPS 1 // Number of time-steps to use backwards-Euler before switching to BDF2.

#if CILIA_TYPE==1

  #define TRANSITION_STEPS 21 // The number of time-steps over which to change the driving torque between strokes, must be >= 1
  #define DT 2.0
  #define PLOT_FREQUENCY_IN_STEPS 10

#else

  #define STEPS_PER_PERIOD 100//400
  // #define SAVES_PER_PERIOD 10//20

#endif

// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
// Derived/redefined parameters (these should be left alone)
// ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#define GEOMETRIC_CILIA (CILIA_TYPE==1)
#define INSTABILITY_CILIA (CILIA_TYPE==0)
#define CONSTANT_BASE_ROTATION (CILIA_TYPE==2)
#define PRESCRIBED_CILIA (CILIA_TYPE==3)
#define NO_CILIA_SQUIRMER (CILIA_TYPE==4)
#define AXONEMAL_MICROTUBULES (CILIA_TYPE==5)
#define DISTRIBUTED_FOLLOWER_FORCE (CILIA_TYPE==6)
#define CHAK_AXONEME (CILIA_TYPE==7)

#define INFINITE_PLANE_WALL (BODY_OR_SURFACE_TYPE==0)
#define SADDLE_BODIES (BODY_OR_SURFACE_TYPE==1)
#define SURFACE_OF_REVOLUTION_BODIES (BODY_OR_SURFACE_TYPE==2)
#define TORUS_BODIES (BODY_OR_SURFACE_TYPE==3)
#define FREE_SPACE (BODY_OR_SURFACE_TYPE==4)
#define RIGID_WALL (BODY_OR_SURFACE_TYPE==5)

#define STOKES_DRAG_MOBILITY (MOBILITY_TYPE==0)
#define RPY_MOBILITY (MOBILITY_TYPE==1)
#define WEAKLY_COUPLED_FILAMENTS_RPY_MOBILITY (MOBILITY_TYPE==2)
#define UAMMD_FCM (MOBILITY_TYPE==3)
#define CUFCM (MOBILITY_TYPE==4)

#define USE_BROYDEN_FOR_EVERYTHING (SOLVER_TYPE==0)
#define USE_GMRES_FOR_LINEAR_SYSTEM (SOLVER_TYPE==1)

#define READ_INITIAL_CONDITIONS_FROM_BACKUP ((INITIAL_CONDITIONS_TYPE ==1) || (INITIAL_CONDITIONS_TYPE == 2))
#define PRESCRIBE_INITIAL_CONDITIONS (INITIAL_CONDITIONS_TYPE == 3)

#define PRESCRIBED_BODY_VELOCITIES (BODY_CONDITIONS == 0)
#define PRESCRIBED_BODY_FORCES (BODY_CONDITIONS == 1)
#define PRESCRIBED_BODY_F_AND_OMEGA (BODY_CONDITIONS == 2)

#define PI 3.14159265358979323846264338327950288

// #define SIMULATION_CONFIG_NAME SIMULATION_NAME ".par"
// #define SIMULATION_BACKUP_NAME SIMULATION_NAME ".backup"
// #define SIMULATION_LIEALGEBRA_CONFIGURATION_NAME SIMULATION_NAME "_liealgebra_configuration.dat"
// #define SIMULATION_BODY_STATE_NAME SIMULATION_NAME "_body_states.dat" // Blob states are recoverable from body states.
// #define SIMULATION_SEG_STATE_NAME SIMULATION_NAME "_seg_states.dat"
// #define SIMULATION_BODY_VEL_NAME SIMULATION_NAME "_body_vels.dat" // Blob velocities are recoverable from body velocities.
// #define SIMULATION_SEG_VEL_NAME SIMULATION_NAME "_seg_vels.dat"
// #define SIMULATION_BLOB_FORCES_NAME SIMULATION_NAME "_blob_forces.dat" // Body forces are recoverable from blob forces.
// #define SIMULATION_SEG_FORCES_NAME SIMULATION_NAME "_seg_forces.dat"

#define DELETE_CURRENT_LINE "                                                                                                               " << "\r"

//#define NTOTAL (NSWIM*(NFIL*NSEG + NBLOB))

#if USE_BROYDEN_FOR_EVERYTHING

  #define NBROY (3*NSWIM*(NBLOB + 2*(NFIL*NSEG + 1)))

#else

  #define NBROY (6*(NSWIM*NFIL*NSEG + NSWIM))

#endif

#if !GEOMETRIC_CILIA

  #define PLOT_FREQUENCY_IN_STEPS (STEPS_PER_PERIOD/SAVES_PER_PERIOD)

#endif

#if INSTABILITY_CILIA || AXONEMAL_MICROTUBULES || DISTRIBUTED_FOLLOWER_FORCE

  #define REPULSIVE_FORCE_FACTOR 0.0//10//2.0 // How much stronger is the barrier force than the driving force.

#elif CONSTANT_BASE_ROTATION

  #define DT (2.0*PI/(BASE_ROTATION_RATE*STEPS_PER_PERIOD))
  #define REPULSIVE_FORCE_FACTOR 1.0
  #define END_FORCE_MAGNITUDE (0.1*KB1) // There isn't really an end force, it's just used to define the repulsion.

#elif PRESCRIBED_CILIA

  #define DT (1.0/STEPS_PER_PERIOD) // Pick T = 1.

  #if USE_BROYDEN_FOR_EVERYTHING

    #error "The fully-prescribed cilia motion option currently doesn't support using Broyden's method to solve the system."

  #endif

  #if WRITE_GENERALISED_FORCES

    #define DYNAMIC_PHASE_EVOLUTION false
    #define DYNAMIC_SHAPE_ROTATION false
    #define NSWIM 1
    #define NFIL 1
    #define TOTAL_TIME_STEPS STEPS_PER_PERIOD
    #define INITIAL_CONDITIONS_TYPE 0

  #endif

  #define BUILD_A_BEAT (SHAPE_SEQUENCE==0)

  #define FIT_TO_DATA_BEAT (SHAPE_SEQUENCE != 0)
  #define FULFORD_AND_BLAKE_BEAT (SHAPE_SEQUENCE==1)
  #define CORAL_LARVAE_BEAT (SHAPE_SEQUENCE==2)

#endif

#if INFINITE_PLANE_WALL || FREE_SPACE

  #define NSWIM 1
  // #define NBLOB 0
  //#define NTOTAL (NFIL*NSEG)
  #define NBROY (6*NFIL*NSEG)
  #define BODY_CONDITIONS 0
  #define RSEG 1.0
  #define MU 1.0

  #define RECTANGULAR_SEEDING (SEEDING_TYPE==0)
  #define HEXAGONAL_SEEDING (SEEDING_TYPE==1)
  #define AXONEMAL_SEEDING (SEEDING_TYPE==2)
  #define FCM_RECTANGULAR_SEEDING (SEEDING_TYPE==3)
  #define FCM_LATTICE_SEEDING (SEEDING_TYPE==4)

#endif

#if NO_CILIA_SQUIRMER

  #define NFIL 0
  //#define NTOTAL (NSWIM*NBLOB)
  #define DT (1.0/STEPS_PER_PERIOD) // Pick T = 1.

  #if !SURFACE_OF_REVOLUTION_BODIES

    #error "Squirmer-type simulations are only compatible with surface-of-revolution bodies."

  #endif

#endif

#if SURFACE_OF_REVOLUTION_BODIES

  #define UNIFORM_SEEDING (SEEDING_TYPE==0)
  #define EQUATORIAL_SEEDING (SEEDING_TYPE==1)
  #define PLATY_SEEDING (SEEDING_TYPE==2)

#endif

#if RIGID_WALL

  #define RECTANGULAR_SEEDING (SEEDING_TYPE==0)
  #define HEXAGONAL_SEEDING (SEEDING_TYPE==1)

#endif

#if WEAKLY_COUPLED_FILAMENTS_RPY_MOBILITY

  #if !PRESCRIBED_CILIA

    // This is because I've only worked it out for forces along the filament, not torques as well.
    // It also means we don't have to be concerned about calculating the total force and total first moment on each filament prior to
    // the barrier_forces(...) call, because this does nothing for prescribed-shape filaments.
    #error "The weakly-coupled-filaments mobility currently only supports filaments which follow a prescribed sequence of shapes."

  #endif

#endif

#if UAMMD_FCM

  #define RBLOB RSEG // FCM requires that all radii are the same.

#endif

#define DEFINED_BUT_EMPTY(VAR) ((~(~VAR + 0) == 0) && (~(~VAR + 1) == 1)) // Macro magic...

// This is just how we've ended up defining the length in these different cases.
// The length is always a bit ambiguous up to DL anyway; e.g. when we try to reproduce
// the results in Landau and Lifshitz for an elastic filament under a load at the free end,
// we actually need to use the PRESCRIBED_CILIA definition instead
// (because nothing elastic happens outside of that part of the filament).
#if PRESCRIBED_CILIA

  #define FIL_LENGTH (DL*(NSEG-1))

#else

  #define FIL_LENGTH (DL*NSEG)

#endif

#if (DYNAMIC_SHAPE_ROTATION && (BODY_CONDITIONS != 0))

  #error "I haven't implemented the preconditioner for free bodies with DYNAMIC_SHAPE_ROTATION enabled yet..."

#endif

#endif // MY_CONFIG_HEADER_INCLUDED
