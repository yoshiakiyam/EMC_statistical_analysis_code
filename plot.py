

%matplotlib inline
import matplotlib as mat
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
#sns.stripplot(data=data_list, orient="vertical",color = 'red',)
dt = pd.read_csv("larvae_data3.csv")
third_instar = dt['Third Instar']

third_instar = third_instar[: len(third_instar) - 4]

second_instar =dt['Second Instar']
plot = sns.stripplot(data=third_instar) 
plot = sns.stripplot(data=second_instar)

plot.set_title("Distribution of ratio of bending frequency between second and third instar larvae")
plot.set(ylabel = "Bending frequency under heat/room temperature")