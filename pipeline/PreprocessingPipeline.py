from utilities.preprocessorutil import find_col
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler,MinMaxScaler

"""
Phase 1 of the pipeline
Does processes like:
    Filling null values
    Encoding
    Scaling
"""
class Preprocessor:
    def __init__(self,df,target_variable):
        self.__df = df 
        self.__columns = find_col(self.__df)
        self.__num_col = find_col(self.__df,coltype="numerical")
        self.__cat_col = find_col(self.__df,coltype="categorical")
        self.__target = target_variable
        self.__scaled_col = []
        self.__split_data=False
        self.__scalers = None

    def __delete_useless_col(self):
        pass
    def __fill_null_values(self):
        if(self.__target!=None):
            self.__df = self.__df.dropna(subset=[self.__target]) 
        null_col=find_col(self.__df,coltype="null")
        for col in null_col:
            if(col in self.__num_col):
                median_value = self.__df[col].median()
                self.__df[col] = self.__df[col].fillna(median_value)
            else:
                mode_value = self.__df[col].mode()
                self.__df[col] = self.__df[col].fillna(mode_value)

        

    def __split(self,test_size=0.2):
        x_train, x_test, y_train, y_test = train_test_split(
            self.__df.drop(columns=[self.__target]),  
            self.__df[self.__target],                
            test_size=test_size, 
            random_state=42
        )
        return x_train,x_test,y_train,y_test
        



    def __scaling(self):
        #standardscaling
        #labelencoding
        self.__scalers={}
        for col in self.__num_col:
            col_min=self.__df[col].min()
            col_max=self.__df[col].max()
            col_range=col_max-col_min
            if(col_range<=1.0):
                continue 
            if(abs(self.__df[col].skew())<1.0):
                scaler=StandardScaler()
            else:
                scaler=MinMaxScaler()
            scaler.fit(self.__df[[col]])
            self.__scalers[col] = scaler

    def __encoding(self):

        if(len(self.__cat_col)==0):
            print("There is no cat col")
            return 
        else:
            

            

            
    
            

        
    
        
        
    
