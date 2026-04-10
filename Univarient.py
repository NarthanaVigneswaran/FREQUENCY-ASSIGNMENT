class Univarient():
     def quanQual(dataset):
            quan = []
            qual = []

            for columnName in dataset.columns:
                if dataset[columnName].dtypes == "O":
                    qual.append(columnName)
                else:
                    quan.append(columnName)

            return quan, qual  
 
    def freqTable(columnName,dataset):
            freqTable=pd.DataFrame(columns=["Unique_values","Frequency","Relative Frequency","Cusum"])
            freqTable["Unique_values"]=dataset[columnName].value_counts().index
            freqTable["Frequency"]=dataset[columnName].value_counts().values
            freqTable["Relative Frequency"]=(freqTable["Frequency"]/103)
            freqTable["Cusum"]=freqTable["Relative Frequency"].cumsum()
            return freqTable
    def Univarient(dataset,quan):
            descriptive=pd.DataFrame(index=["mean","median","mode","Q1:25%","Q2:50%",
                                        "Q3:75%","99%","Q4:100%","IQR","1.5rule","Lesser","Greater","Min","Max"],columns=quan)
            for columnName in quan:
                descriptive[columnName]["mean"]=dataset[columnName].mean()
                descriptive[columnName]["median"]=dataset[columnName].median()
                descriptive[columnName]["mode"]=dataset[columnName].mode()[0]
                descriptive[columnName]["Q1:25%"]=dataset.describe()[columnName]["25%"]
                descriptive[columnName]["Q2:50%"]=dataset.describe()[columnName]["50%"]
                descriptive[columnName]["Q3:75%"]=dataset.describe()[columnName]["75%"]
                descriptive[columnName]["99%"]=np.percentile(dataset[columnName],99)
                descriptive[columnName]["Q4:100%"]=dataset.describe()[columnName]["max"]
                descriptive[columnName]["IQR"]=descriptive[columnName]["Q3:75%"]-descriptive[columnName]["Q1:25%"]
                descriptive[columnName]["1.5rule"]=1.5*descriptive[columnName]["IQR"]
                descriptive[columnName]["Lesser"]=descriptive[columnName]["Q1:25%"]-descriptive[columnName]["1.5rule"]
                descriptive[columnName]["Greater"]=descriptive[columnName]["Q3:75%"]+descriptive[columnName]["1.5rule"]
                descriptive[columnName]["Min"]=dataset[columnName].min()
                descriptive[columnName]["Max"]=dataset[columnName].max()
            return descriptive
    
    def check_outlier_columns(descriptive,quan):
        lesser = []
        greater= []
        for columnName in quan:
            if descriptive[columnName]["Min"] < descriptive[columnName]["Lesser"]:
                lesser.append(columnName)
                if descriptive[columnName]["Max"] > descriptive[columnName]["Greater"]:
                    greater.append(columnName)
                    return lesser,greater
                
    def replace_outlier_columns(dataset,descriptive,lesser,greater):
        for columnName in lesser:
            dataset[columnName] [dataset[columnName] < descriptive[columnName]["Lesser"]]=descriptive[columnName]["Lesser"]
            for columnName in greater:
                dataset[columnName] [dataset[columnName] > descriptive[columnName]["Greater"]]=descriptive[columnName]["Greater"]
                return dataset          
