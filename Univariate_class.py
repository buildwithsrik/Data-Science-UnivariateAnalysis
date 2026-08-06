class Univariate_data:
    
    def QualQuan(dataset):
        Qualitative=[]
        Quantitative=[]
        for col in dataset.columns:
            if dataset[col].dtype == 'O':
                Qualitative.append(col)
            else:
                Quantitative.append(col)
        return  Qualitative,Quantitative        
    
    def FreqTab(column,dataset):
        import pandas as pd
        FreqTable=pd.DataFrame(columns=["Unique_Values","Frequency","Relative_Frequency","Cusum"])
        FreqTable["Unique_Values"]=dataset[column].value_counts().index
        FreqTable["Frequency"]=dataset[column].value_counts().values
        FreqTable["Relative_Frequency"]=(FreqTable["Frequency"]/215)
        FreqTable["Cusum"]=FreqTable["Relative_Frequency"].cumsum()
        return FreqTable
    
    def OutlierColumnNames(Quan,descriptive):
        lesser=[]
        greater=[] 
        for column in Quan:
            if descriptive[column]["Min"]<descriptive[column]["Lesser"]:
                lesser.append(column)
            if descriptive[column]["Max"]>descriptive[column]["Greater"]:    
                greater.append(column)
        return lesser,greater      
    
    def ReplacingOutlier(greater,lesser,dataset,descriptive):
        for column in greater:
            b=descriptive[column]["Greater"]
            for value in dataset[column]:
                if value > b:
                    dataset[column]=descriptive[column]["Greater"]  
        for column in lesser:
            a=descriptive[column]["Lesser"]
            for value in dataset[column]:
                if value < a:
                    dataset[column]=descriptive[column]["Lesser"]        
        return dataset 