// Include guard
#ifndef MY_GLOBALS_HEADER_INCLUDED
#define MY_GLOBALS_HEADER_INCLUDED

#include "../../config.hpp"

__device__ int NBLOB_d;
__device__ int NSEG_d;
__device__ int NFIL_d;
__device__ double DIMENSIONLESS_FORCE_d;
__device__ double NEXIN_SPRING_CONSTANT_d;
__device__ int TOTAL_TIME_STEPS_d;
__device__ double DT_d;
__device__ int NTOTAL_d;
__device__ int FOLLOWER_FORCE_d;
__device__ double FIL_LATTICE_Y_SPACING_d;
__device__ double FIL_LATTICE_X_SPACING_d;
__device__ double KB1_d;
__device__ double KB2_d;
__device__ double KT_d;
__device__ double PREFERRED_CURVATURE_ANGLE_d;

#endif // MY_GLOBALS_HEADER_INCLUDED