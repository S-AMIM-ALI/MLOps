import pandas as pd
import  os
data={
    "Name":["Alice","Bob","Charlie"],
    "Age":[20,30,50],
    "City":["NW","LS","NY"]

}
df=pd.DataFrame(data)
new_row_col={"Name":'GF1','Age':20,'City':"city1"}
df.loc[len(df.index)]=new_row_col

new_row_col2={"Name":'GF2','Age':28,'City':"city2"}
df.loc[len(df.index)]=new_row_col2

data_dir='data'
os.makedirs(data_dir,exist_ok=True)
file_path=os.path.join(data_dir,'sample_data.csv')
df.to_csv(file_path,index=False)
print(f"CSV file saved to path {file_path}")