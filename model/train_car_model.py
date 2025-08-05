import numpy as np
import pandas as pd
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline # Corrected from lowercase 'pipeline'
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score # Added comma

df=pd.read_csv("C:/Users/AM COMPUTERS/Desktop/car price prediction/CAR DETAILS FROM CAR DEKHO.csv")

df.drop('name',axis=1,inplace=True)

current_year=2025
df['car_age']=current_year-df['year']
df.drop('year',axis=1,inplace=True)

x=df.drop('selling_price',axis=1)

y=df['selling_price']

categorical_cols=x.select_dtypes(include='object').columns.tolist()
preprocessor=ColumnTransformer(
    transformers=[
        ('cat',OneHotEncoder(handle_unknown='ignore'),categorical_cols)],remainder='passthrough')
pipeline=Pipeline(steps=[
   ('preprocessor',preprocessor),
   ('model',RandomForestRegressor(n_estimators=100,random_state=42))])
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.30,random_state=1)
x_train
pipeline.fit(x_train,y_train)
y_pred=pipeline.predict(x_test)
from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

model_path="car_price_model.pkl"
joblib.dump(pipeline, model_path)

print("successfull")

