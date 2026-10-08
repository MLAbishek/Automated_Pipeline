from utilities.preprocessorutil import find_col
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler,MinMaxScaler,TargetEncoder,OneHotEncoder

"""
Phase 1 of the pipeline
Does processes like:
    Filling null values
    Encoding
        -OneHotEncoding
        -TargetEncoding
    Scaling
        -StandardScaling
        -MinMaxScaling
"""
class Preprocessor:
    def __init__(self,df,target_variable):
        self.__df = df 
        self.__columns = find_col(self.__df)
        self.__num_col = find_col(self.__df,coltype="numerical")
        self.__cat_col = find_col(self.__df,coltype="categorical")
        self.__target = target_variable
        self.__split_data=False
        self.__scalers = None
        self.__encoders = None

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
        self.__encoders = {}

        if(len(self.__cat_col)==0):
            print("There is no cat col")
            return 
        else:
            cat_col = self.__cat_col
            for col in cat_col:
                if(len(self.__df[col].unique().tolist())>10):
                    #apply target encoding make sure we use cross validation to 
                    #remove target leakage.
                    encoder = TargetEncoder(smooth="auto",cv=5,random_state=42)
                    self.__df[col]=encoder.fit_transform(self.__df[[col]],self.__df[self.__target])
                    self.__encoders[col]=encoder                    
                else:
                    encoder = OneHotEncoder(sparse_output=False)
                    encoded_arrays = encoder.fit_transform(self.__df[[col]])
                    encoded_df = pd.DataFrame(
                        encoded_arrays,
                        columns=encoder.get_feature_names_out([col])
                    )
                    self.__df = pd.concat(
                        [self.__df,encoded_df],
                        axis = 1
                    ).drop(columns=[col])
                    self.__encoders[col]=encoder



                    



                    
                    
            


            

            
    
            

        
    
        
        
    
