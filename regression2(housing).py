import pandas as pd
import pickle
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge
from sklearn.svm import SVR

data = pd.read_csv('Housing.csv')

label = LabelEncoder()
data['airconditioning'] = label.fit_transform(data['airconditioning'])

pickle.dump(label, open('label.pkl','wb'))

X = data[['area','bedrooms','bathrooms','stories','airconditioning','parking']]
y = data['price']

X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.3,random_state=42
)

linear_model = LinearRegression()
linear_model.fit(X_train,y_train)

ridge_model = Ridge()
ridge_model.fit(X_train,y_train)

svm_model = SVR()
svm_model.fit(X_train,y_train)

pickle.dump(linear_model, open('linear_model.pkl','wb'))
pickle.dump(ridge_model, open('ridge_model.pkl','wb'))
pickle.dump(svm_model, open('svm_model.pkl','wb'))

print("Models saved successfully")