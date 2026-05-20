import pandas as pd
import numpy as np
import os
path = "F:/test/dataO/"
dirs = os.listdir(path)
for file in dirs:
    read_path = path+file
    print (read_path)



    input1 = np.genfromtxt(path + file, delimiter=",")

    input2 = np.genfromtxt ( 'D:/CLEAR/wholeO/2-total.csv', delimiter=",")

    d1 = np.array(input1[:,1:4])
    d2 = np.array(input2[:,1:4])
#print(d1,d2)
    delta = d2-d1
#print(delta)
    dis = np.sqrt(np.square(delta[:,0]) + np.square(delta[:,1]) + np.square(delta[:,2]))


    #data =  str(dis[0:924]) +'\n'
    #fo = open( 'C:/Users/USER/Desktop/10.31/d22/longBC/'+file, "w" )
    #fo.write( str_list )
    np.savetxt('F:/test/LO/'+file,dis, delimiter=',')
    #path = 'C:/Users/USER/Desktop/10.31/d22/longBC/'+file
    #df = pd.read_csv(read_path,header=None,index_col=0)
    #df.to_csv(path,header=False)
