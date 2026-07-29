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