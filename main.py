%matplotlib inline
import matplotlib as mat
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
dt = pd.read_csv("larvae_data3.csv")
third_instar = dt['Third Instar']

third_instar = third_instar[: len(third_instar) - 5]

second_instar =dt['Second Instar']

second_instar=np.array(second_instar)
third_instar=np.array(third_instar)

second_median = np.median(second_instar)
third_median =  np.median(third_instar)

m_obs = abs(second_median-third_median)








bigbox = np.concatenate((second_instar,third_instar))
n=100000
result_list= np.zeros(n)

for i in range(n):
    random_a = np.random.choice(bigbox, 53)
    random_b = np.random.choice(bigbox, 47)
    
    random_a_median = np.median(random_a)
    random_b_median = np.median(random_b)
    
    random_median_difference = random_a_median-random_b_median
    
    result_list[i] = random_median_difference
    
    
null_distribution_median = np.median(result_list)

other_limit = -1*(m_obs-null_distribution_median)

p=sns.displot(data=result_list,bins=25)
p.set(xlabel="Median Difference in ratio of bending frequency")

plt.axvline(m_obs, color="red")
plt.axvline(other_limit, color="red")

total_result = np.sum(result_list>=m_obs)+np.sum(result_list<=other_limit)   

p_value = total_result/n


print("our p_value is: {}".format(p_value))






#------------------------------------------------------------------------------------------------------------
"""
ci_result_list= np.zeros(10000)

for i in range(10000):
    random_a = np.random.choice(second_instar, 53,replace = True)
    random_b = np.random.choice(third_instar, 47,replace = True)
    
    random_a_median = np.median(random_a)
    random_b_median = np.median(random_b)
    
    random_median_difference = abs(random_a_median-random_b_median)
    
    ci_result_list[i] = random_median_difference
    

ci_result_list.sort()

lower_bound = (2*m_obs - ci_result_list[49]) #calculate lower boundary



upper_bound = (2*m_obs - ci_result_list[9949])#calculate upper boundary


p=sns.displot(data=ci_result_list,bins=25)
p.set(xlabel="Median difference in ratio of bending frequency")

plt.axvline(lower_bound, color="red")
plt.axvline(upper_bound, color="red")

print('99% confidence interval: {} , {}'.format(round(upper_bound,3),round(lower_bound,3)))


"""