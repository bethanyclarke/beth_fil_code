import numpy as np
import driver
import arnoldi
import newton_solver
import os
import math

def main():
    
    NSEG = 20      # Number of segments
    NFIL = 15       # Number of filaments
    k = 0 # Spring constant
    y_spacing_const = 2 # Note: this is applied as a spacing of L/y_spacing_const
    x_spacing_const = 1 # Note: this is applied as a spacing of L/x_spacing_const

    # Box size:
    nx = 20
    ny = 150
    nz = 200
    boxsize = 44

    # Rigid wall seeding
    blob_x_spacing = 4.4 # Distance between blobs (NB: blobs have radius 1, so this value must be larger than 2)
    blob_y_spacing = blob_x_spacing
    blob_x_grid_dim = boxsize/blob_x_spacing
    blob_y_grid_dim = (ny/nx) * boxsize/blob_y_spacing
    NBLOB = int(blob_x_grid_dim*blob_y_grid_dim)

    # Fixing alpha, beta, f
    KB1 = 18000
    KT = KB1
    beta = 2
    KB2 = beta*KB1
    preferred_curvature_angle = 3*math.pi/4
    # preferred_curvature_angle_range = np.linspace(3*math.pi/4,0,20)
    # Parameters for analysis
    # fixT = 0 # Steady solution (fixT = 1) or periodic (fixT = 0)
    sim_3D = 1 #0 if 2D, otherwise 3D

    # # for preferred_curvature_angle in preferred_curvature_angle_range:
    # f_range = np.linspace(42,100,30)
    # input_filename = "symmetric_whirling_mcw.dat"
    # JFNK_output_filename = input_filename
    # eigenvalue_output_filename =  "symmetric_whirling_mcw_evals.dat"
    # eigenvector_output_filename = "symmetric_whirling_mcw_evecs.dat"
    # fixT = 0
    # new_x = find_new_x(fixT,NSEG,NFIL,input_filename)
    # ndts = find_ndts(fixT)
    # ndts = 400
    # # stability_analysis_only(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize,blob_x_spacing,blob_y_spacing,blob_x_grid_dim)
    # stability_analysis_continuation(f_range,k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

    # for preferred_curvature_angle in preferred_curvature_angle_range:
    f_range = np.linspace(44,100,57)
    input_filename = "MCW_15fil_changing_f.dat"
    JFNK_output_filename = input_filename
    eigenvalue_output_filename =  "MCW_15fil_changing_f_evals.dat"
    eigenvector_output_filename = "MCW_15fil_changing_f_evecs.dat"
    fixT = 0
    new_x = find_new_x(fixT,NSEG,NFIL,input_filename)
    ndts = find_ndts(fixT)
    ndts = 200
    # stability_analysis_only(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize,blob_x_spacing,blob_y_spacing,blob_x_grid_dim)
    stability_analysis_continuation(f_range,k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

    # # Box size:
    # nx = 20
    # ny = 20
    # nz = 200
    # boxsize = 44

    # # Rigid wall seeding
    # blob_x_spacing = 4.4 # Distance between blobs (NB: blobs have radius 1, so this value must be larger than 2)
    # blob_y_spacing = blob_x_spacing
    # blob_x_grid_dim = boxsize/blob_x_spacing
    # blob_y_grid_dim = (ny/nx) * boxsize/blob_y_spacing
    # NBLOB = int(blob_x_grid_dim*blob_y_grid_dim)

    # # Fixing alpha, beta, f
    # KB1 = 18000
    # KT = KB1
    # beta = 2
    # KB2 = beta*KB1
    # # preferred_curvature_angle = 3*math.pi/4
    # preferred_curvature_angle_range = np.linspace(3*math.pi/4,0,20)
    # preferred_curvature_angle_range = preferred_curvature_angle_range[1:]
    # # fixT = 0 # Steady solution (fixT = 1) or periodic (fixT = 0)
    # sim_3D = 1 #0 if 2D, otherwise 3D
    # NFIL = 1
    # f_range = np.array([40])
    # input_filename = "singlefil.dat"
    # JFNK_output_filename = input_filename
    # eigenvalue_output_filename =  "singlefil_evals.dat"
    # eigenvector_output_filename = "singlefil_evecs.dat"
    # fixT = 0
    # new_x = find_new_x(fixT,NSEG,NFIL,input_filename)
    # ndts = find_ndts(fixT)
    # ndts = 400
    # for preferred_curvature_angle in preferred_curvature_angle_range:
    # # stability_analysis_only(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize,blob_x_spacing,blob_y_spacing,blob_x_grid_dim)
    #     stability_analysis_continuation(f_range,k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

    return 0

def stability_analysis_only(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,ndts,input_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize,blob_x_spacing,blob_y_spacing,blob_x_grid_dim):

    dat = np.loadtxt(input_filename)
    preferred_curvature_angle_range = dat[:,0]
    new_x_range = dat[:,1:]

    for i in range(len(preferred_curvature_angle_range)):
        if i>0:
            preferred_curvature_angle = 0#preferred_curvature_angle_range[i]
            follower_force = preferred_curvature_angle_range[i]#40
            print(follower_force)
            new_x = new_x_range[i,:]

            new_x = track_solution(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,input_filename,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
            save_solution(np.concatenate(([preferred_curvature_angle],new_x)),input_filename)
            print(new_x)

            flag = 0
            while flag == 0:
                flag = find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,preferred_curvature_angle,np.zeros(NFIL*(3*NSEG-3)), nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
                print(flag)
            print('Stability analysis complete')

def stability_analysis_singlepoint(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,follower_force,KB1,KB2,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):
    # If trying one value (steady or periodic)
    new_x = track_solution(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,JFNK_output_filename,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
    find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,follower_force, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

def stability_analysis_continuation(f_range,k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):

    # Continuation
    print(ndts)
    print(new_x[0]/ndts)


    for follower_force in f_range:
        follower_force = follower_force

        # # Better T approx
        # dat = np.loadtxt(JFNK_output_filename)
        # # print(dat.shape)
        # y1 = dat[-2,1]
        # y2 = dat[-1,1]
        # x1 = dat[-2,0]
        # x2 = dat[-1,0]    
        # # print('First val' + str(new_x[0]))
        # new_x[0] = (y1*follower_force - y2*follower_force - x2*y1 + x1*y2)/(x1-x2)
        # print('Guess for period: ' + str(new_x[0]))
        
        print("Follower force = " + str(follower_force) + ", new_x = " + str(new_x))
        new_x = track_solution(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,JFNK_output_filename,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        save_solution(np.concatenate(([follower_force],new_x)),JFNK_output_filename)
        print('JFNK analysis complete')
        
        # flag = 0
        # while flag == 0:
        #     flag = find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,preferred_curvature_angle,np.zeros(NFIL*(3*NSEG-3)), nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        #     print(flag)
        # print('Stability analysis complete')
        # find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,preferred_curvature_angle,np.zeros(NFIL*(3*NSEG-3)), nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        # print('Stability analysis complete')
        # find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,preferred_curvature_angle,np.zeros(NFIL*(3*NSEG-3)), nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        # print('Stability analysis complete')

def stability_analysis_continuation_changingcurvature(follower_force,k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle_range,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):

    # Continuation
    print(ndts)
    print(new_x[0]/ndts)

    for preferred_curvature_angle in preferred_curvature_angle_range:
        print("Follower force = " + str(follower_force) + ", new_x = " + str(new_x))
        new_x = track_solution(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,JFNK_output_filename,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        save_solution(np.concatenate(([preferred_curvature_angle],new_x)),JFNK_output_filename)
        print('JFNK analysis complete')
        find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,preferred_curvature_angle, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        print('Stability analysis complete')

def stability_analysis_continuation_changingbendingmodulus(follower_force,k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2_range,KT,fixT,new_x,ndts,JFNK_output_filename,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):

    # Continuation
    print(ndts)
    print(new_x[0]/ndts)

    for KB2 in KB2_range:
        print("Follower force = " + str(follower_force) + ", new_x = " + str(new_x))
        new_x = track_solution(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,JFNK_output_filename,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        save_solution(np.concatenate(([KB2],new_x)),JFNK_output_filename)
        print('JFNK analysis complete')
        find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,KB2,np.zeros(57), nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)
        print('Stability analysis complete')

def stability_analysis_vertical_equilib(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,fixT,ndts,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):

    new_x = np.concatenate(([0.1],np.zeros(3*(NSEG-1)*NFIL)))
    f = np.linspace(0,100,201)
    for i in range(f.shape[0]):
        follower_force = f[i]
        find_eigenmodes(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,eigenvalue_output_filename,eigenvector_output_filename,sim_3D,preferred_curvature_angle,follower_force, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

def find_new_x(fixT,NSEG,NFIL,filename):
    if fixT == 1: return np.concatenate(([0.2],1e-2 * np.random.standard_normal(3*(NSEG-1)*NFIL))) # Current best x and ndts
    else: new_x = np.loadtxt(filename); return new_x[-1,1:]

def find_ndts(fixT):
    if fixT == 1: return 10
    else: return 200

def track_solution(k,NBLOB,NSEG,NFIL,y_spacing_const,x_spacing_const,KB1,KB2,KT,follower_force,ndts,fixT,new_x,output_filename,preferred_curvature_angle,nx,ny,nz,boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):

    print('in track_solution')
    # Define 'global variables'
    epsJ = 1e-5 # 1e-6  # epsilon used in Jacobian approximation
    n = 3*(NSEG-1)*NFIL+1  # Dimension of system, including unknown params
    mgmres = 40  # 10  # max GMRES iterations
    nits = 150  # max Newton iterations
    rel_err = 1e-6  # 1e-8 Relative error |F|/|x|

    # These rarely need changing for any problem:
    del_value = -1
    mndl = 1e-20
    mxdl = 1e20
    gtol = 1e-3  # 1e-4

    newton = newton_solver.NEWTON_SOLVER(new_x, epsJ, ndts, fixT, k, follower_force, NBLOB, NSEG, NFIL, y_spacing_const, x_spacing_const, KB1, KB2, KT, preferred_curvature_angle, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

    # Scale parameters by |x| then call black box
    d = np.sqrt(np.sum(newton.new_x[1:] * newton.new_x[1:]))

    if fixT == 1:
        tol = rel_err
        del_value = del_value
        mndl = mndl
        mxdl = mxdl
    else:
        tol = rel_err * d
        del_value = del_value * d
        mndl = mndl * d
        mxdl = mxdl * d

    info = 1

    info = newton.NewtonHook(mgmres, n, gtol, tol, del_value, mndl, mxdl, nits, info)

    # print(newton.new_x)

    return newton.new_x

def save_solution(data,filename):
    os.chdir("../stability/")

    with open(filename, "ab") as  f:
        f.write(b"\n")
        np.savetxt(f, data, newline = " ")

    return

def find_eigenmodes(k,nblob,nseg,nfil,y_spacing_const,x_spacing_const,KB1,KB2,KT,f,ndts,fixT,new_x,eval_filename,evec_filename,sim_3D,preferred_curvature_angle,varying,evec, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim):

    # Initialisation
    Num_evals = 6

    #if (fixT == 1): # Steady state (vertical equilibrium
    #    Ustar = np.zeros(3*(nseg-1)*nfil)
    #else:           # Periodic solution, given by fed-in data
    Ustar = new_x[1:]

    T = new_x[0]
    dt = T/ndts

    d = driver.DRIVER()
    a = arnoldi.ARNOLDI(nseg,nfil,Ustar,Num_evals)

    # These are always changed at the beginning of each Arnoldi iteration
    d.change_variables(nblob, nseg, nfil, f, k, y_spacing_const, x_spacing_const, ndts, dt, KB1, KB2, KT, preferred_curvature_angle, nx, ny, nz, boxsize, blob_x_spacing, blob_y_spacing, blob_x_grid_dim)

    simulation_file = d.update_globals_file() 

    # Begin arnoldi iterations
    flag = a.arnoldi_for_eigenvalues(sim_3D, Num_evals, simulation_file, d.dir, T, varying, eval_filename, evec_filename,evec)
    return flag
main()