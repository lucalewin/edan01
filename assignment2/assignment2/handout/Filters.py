
import random
import numpy as np

from models import *


#
# Add your Filtering / Smoothing approach(es) here
#
class FilterSmoother:
    def __init__(self, probs, tm, om, sm):
        self.__tm = tm
        self.__om = om
        self.__sm = sm
        self.__current_f = probs # initialising with dummy/step0-values
        self.__current_fb = probs # initialising with dummy/step0-values
        
        
    # sensorR is the sensor reading (index!) in step t_plus_one, f_t is the probability distribution in step t
    #
    # self.__current_f is the probability distribution resulting from the filtering    
    def filter(self, sensorR: int, f_t: np.ndarray) -> np.ndarray :        #print( self.__f)
        T_transp = self.__tm.get_T_transp()
        f_pred = np.dot(T_transp, f_t)

        O_matrix = self.__om.get_o_reading(sensorR)
        f_updated = np.dot(O_matrix, f_pred)

        self.__current_f = f_updated / np.sum(f_updated)

        return self.__current_f

    # sensor_r_seq is the sequence (array) with the t-k sensor readings for smoothing, 
    # f_k is the filtered result (f_vector) for step k
    # OBS: f_k is not necessarily the same as self.__current_f, but it *can* be; that depends on how you handle the control
    # loop(s) for filtering and smoothing. The assumption made by Elin is that the control loop over t is *outside* the
    # calculations / methods, while the inner loop from t to t-k is inside the smoothing.
    # 
    # self.__current_fb is the smoothed result (fb_vector)
    def smooth(self, sensor_r_seq : np.ndarray, f_k : np.ndarray) -> np.ndarray:
        self.__current_fb = f_k # in case there is no window to smooth over, just return the filtered result

        if len(sensor_r_seq) == 0:
            return f_k

        # 1. Initialize backward message b_t:t as a vector of ones
        b = np.ones(self.__sm.get_num_of_states())
        T = self.__tm.get_T() # Use the standard transition matrix

        # 2. Backward Pass: Iterate through the future readings from t down to k+1
        for r in reversed(sensor_r_seq):
            O_matrix = self.__om.get_o_reading(r) # Get observation likelihood
            # b = T @ O @ b
            b = np.dot(T, np.dot(O_matrix, b))
            
            # Normalize to prevent numbers from becoming too small
            if np.sum(b) > 0:
                b /= np.sum(b)

        # 3. Combine: Smoothed estimate = Normalize(f_k * b)
        fb = f_k * b
        self.__current_fb = fb / np.sum(fb)

        return self.__current_fb
