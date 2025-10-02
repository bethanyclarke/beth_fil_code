import numpy as np
import numpy.linalg as la
import os
import time

class ARNOLDI:

    def __init__(self,NSEG,NFIL,Ustar,Num_evals):
        NTOTAL = 3*(NSEG-1)*NFIL
        self.NTOTAL = NTOTAL
        self.Q = np.zeros((NTOTAL,NTOTAL))
        self.H = np.zeros((NTOTAL,NTOTAL))
        self.AQ = np.zeros((NTOTAL,NTOTAL))
        self.epsilon = 1e-3
        self.tol = 1e-6
        self.old_evalue = 10*np.ones(Num_evals,dtype = np.complex )
        self.difference = 2*self.tol
        self.Ustar = Ustar
    

    def generate_initial_condition(self,sim_3D,evec):
        
        if sim_3D:
            b = np.random.rand(self.NTOTAL)
        else:
            b = np.zeros((int(self.NTOTAL/3),3))
            b[:,1] = np.random.rand(int(self.NTOTAL/3))
            b = np.reshape(b,self.NTOTAL)
        
        b = b-evec
        print(evec)
        b = b/la.norm(b)
        self.Q[:,0] = b
        
        del b
            
    def save_initial_condition(self,k):

        simulation_dir = "../filament/" 
        input_filename = simulation_dir + "input_liealgebra_configuration.dat"

        initial_condition = self.Ustar + self.epsilon * self.Q[:,k]

        np.savetxt(input_filename, initial_condition, newline = " ")

    def delete_old_data_files(self,sim_dir,sim_name):
        output_filename = sim_dir + sim_name
        self.check_if_exists_and_delete(output_filename + "_body_states.dat")
        self.check_if_exists_and_delete(output_filename + "_fil_references.dat")
        self.check_if_exists_and_delete(output_filename + "_liealgebra_configuration.dat")
        self.check_if_exists_and_delete(output_filename + "_seg_forces.dat")
        self.check_if_exists_and_delete(output_filename + "_seg_states.dat")
        self.check_if_exists_and_delete(output_filename + "_seg_vels.dat")
        self.check_if_exists_and_delete(output_filename + ".backup")
        self.check_if_exists_and_delete(output_filename + ".par")

    def check_if_exists_and_delete(self,filename):
        if os.path.exists(filename):
            os.remove(filename)

    def Ax(self,sim_dir,sim_name):

        os.chdir('../filament')
        command = f"./run_cilia_sim.sh"
        os.system(command)

        # Read output data
        output_filename = sim_dir + sim_name + "_liealgebra_configuration.dat"
        
        if os.path.exists(output_filename):
            U = np.loadtxt(output_filename)
        
            # Normalise data
            return np.subtract(U,self.Ustar)/self.epsilon, 1

        else:
            return 0, 0

    def gramschmidt_iteration(self,k,U):
        
        # Carry out Gram-Schmidt on U against Q
        for i in range(k+1):
            qi = self.Q[:, i]
            self.H[i,k] = qi @ U
            U = U - self.H[i,k]*qi

        if k+1 < self.NTOTAL:
            self.H[k+1, k] = la.norm(U)
            self.Q[:, k+1] = U/self.H[k+1, k]

    def log_over_T_and_sort(self,evals,T):

        evals = np.log(np.array(evals,dtype = np.complex_))/T
        idx = evals.argsort()[::-1]   
        evals = evals[idx]

        return evals, idx

    def find_difference(self, k, Num_evals,T):

        new_evals = la.eig(self.H[0:k+1,0:k+1])[0]

        new_evals, idx = self.log_over_T_and_sort(new_evals,T)

        print("New eval: " + str(new_evals[0]) + ", old eval: " + str(self.old_evalue[0]))

        self.difference = la.norm(np.subtract(new_evals[0:Num_evals],self.old_evalue[0:Num_evals]))

        self.old_evalue[0:Num_evals] = new_evals[0:Num_evals]
        print("Max eigenvalues" + str(self.old_evalue))


    def save_evals_and_evecs_to_file(self, k, T, Num_evals, varied_value, eval_filename, evec_filename):

        eigenValues, eigenVectors = la.eig(self.H[0:k,0:k])

        eigenValues, idx = self.log_over_T_and_sort(eigenValues,T)
        eigenValues = np.append([varied_value],eigenValues)

        eigenVectors = self.Q[:,0:k] @ eigenVectors[:,idx]

        os.chdir('../stability')

        with open(eval_filename, "ab") as f:
            np.savetxt(f, eigenValues[0:Num_evals+1], newline = " ")
            f.write(b"\n")

        with open(evec_filename, "ab") as f:
            np.savetxt(f, eigenVectors[:,0:Num_evals], newline = " ")
            f.write(b"\n")

    def check_residual(self):
    
        res = la.norm(self.AQ - np.matmul(self.Q, self.H))
        print(f'Residual: {res}')
        return

    def arnoldi_for_eigenvalues(self, sim_3D, Num_evals, sim_name, sim_dir, T, varied_value, eval_filename, evec_filename, evec):
        # self.generate_initial_condition(sim_3D,evec)
        k = 0

        while np.absolute(self.difference) > self.tol or k < Num_evals:

            self.delete_old_data_files(sim_dir,sim_name)

            flag = 0
            count = 0

            while flag == 0:
                
                print('flag = 0')
                if k == 0:
                    # In this case, this is either the first iteration OR
                    # the initial condition caused the simulation to diverge,
                    # in which case, generate a new initial condition
                    self.generate_initial_condition(sim_3D, evec)

                elif count > 0: 
                    return flag

                self.save_initial_condition(k)

                U, flag = self.Ax(sim_dir,sim_name)
                
                count +=1


            self.AQ[:,k] = U
            self.gramschmidt_iteration(k,U)

            if (k>6):#15#Num_evals):
                self.find_difference(k, Num_evals,T)
            self.check_residual()

            print("Difference at step " + str(k) + " is " + str(self.difference))
            k += 1   

            if (k==len(U)):
                self.save_evals_and_evecs_to_file(k, T, Num_evals, varied_value, eval_filename, evec_filename)
                return flag

        self.save_evals_and_evecs_to_file(k, T, Num_evals, varied_value, eval_filename, evec_filename)
