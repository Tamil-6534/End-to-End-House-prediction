<h1>🏠 House Price Prediction using Machine Learning & Flask</h1>

<h2>📌 Project Overview</h2>
<p>
This project predicts the price of a house based on several housing features using Machine Learning models.
The trained models are deployed using a <b>Flask web application</b>, allowing users to enter house details
through a web interface and receive predicted house prices instantly.
</p>

<p>
The project demonstrates an <b>end-to-end machine learning workflow</b>, including data preprocessing,
model training, model serialization, and deployment.
</p>

<h2>⚙️ Technologies Used</h2>
<ul>
<li>Python</li>
<li>Pandas</li>
<li>NumPy</li>
<li>Scikit-learn</li>
<li>Flask</li>
<li>HTML / CSS</li>
<li>Pickle (Model Serialization)</li>
</ul>

<h2>📊 Dataset</h2>
<p>The project uses the <b>Housing dataset</b>, which contains several features related to houses.</p>

<h3>Features used for prediction</h3>
<table border="1">
<tr>
<th>Feature</th>
<th>Description</th>
</tr>
<tr>
<td>Area</td>
<td>Total area of the house</td>
</tr>
<tr>
<td>Bedrooms</td>
<td>Number of bedrooms</td>
</tr>
<tr>
<td>Bathrooms</td>
<td>Number of bathrooms</td>
</tr>
<tr>
<td>Stories</td>
<td>Number of floors</td>
</tr>
<tr>
<td>Air Conditioning</td>
<td>Whether the house has air conditioning</td>
</tr>
<tr>
<td>Parking</td>
<td>Number of parking spaces</td>
</tr>
</table>

<h3>Target Variable</h3>
<table border="1">
<tr>
<th>Target</th>
<th>Description</th>
</tr>
<tr>
<td>Price</td>
<td>Price of the house</td>
</tr>
</table>

<h2>🧠 Machine Learning Models</h2>
<p>Three regression models are trained and compared:</p>
<ul>
<li>Linear Regression</li>
<li>Ridge Regression</li>
<li>Support Vector Regression (SVR)</li>
</ul>

<p>These models are trained using the <b>Scikit-learn</b> library.</p>

<h2>🔧 Project Workflow</h2>

<h3>1️⃣ Data Preprocessing</h3>
<ul>
<li>Load dataset</li>
<li>Encode categorical features using LabelEncoder</li>
<li>Select important features</li>
</ul>

<h3>2️⃣ Model Training</h3>
<ul>
<li>Split dataset using train_test_split</li>
<li>Train multiple regression models</li>
<li>Evaluate predictions</li>
</ul>

<h3>3️⃣ Model Serialization</h3>
<p>The trained models are saved using Pickle:</p>

<pre>
linear_model.pkl
ridge_model.pkl
svm_model.pkl
label.pkl
</pre>

<h2>🌐 Flask Web Application</h2>
<p>
The Flask application allows users to input house features through a web interface
and receive predicted prices.
</p>

<h3>User Input</h3>
<ul>
<li>Area</li>
<li>Bedrooms</li>
<li>Bathrooms</li>
<li>Stories</li>
<li>Air Conditioning</li>
<li>Parking</li>
</ul>

<h3>Prediction Process</h3>

<pre>
User Input
      ↓
Flask Web Form
      ↓
Data Processing
      ↓
Machine Learning Model
      ↓
House Price Prediction
      ↓
Result Displayed on Webpage
</pre>

<h2>📁 Project Structure</h2>

<pre>
house-price-prediction
│
├── app.py
├── train_model.py
├── Housing.csv
│
├── linear_model.pkl
├── ridge_model.pkl
├── svm_model.pkl
├── label.pkl
│
├── templates
│     └── index.html
│
└── static
      └── css
</pre>

<h2>🚀 How to Run the Project</h2>

<h3>1️⃣ Install dependencies</h3>

<pre>
pip install pandas numpy scikit-learn flask
</pre>

<h3>2️⃣ Train the models</h3>

<pre>
python train_model.py
</pre>

<p>This will generate the <b>.pkl</b> model files.</p>

<h3>3️⃣ Run Flask application</h3>

<pre>
python app.py
</pre>

<h3>4️⃣ Open in browser</h3>

<pre>
http://127.0.0.1:5000
</pre>

<p>Enter house details and click <b>Predict</b>.</p>

<h2>📷 Web Application Interface</h2>
<p>
The web interface allows users to input house details and obtain predicted prices
from multiple machine learning models.
</p>

<h2>🎯 Key Learning Outcomes</h2>
<ul>
<li>Machine Learning model training</li>
<li>Feature encoding</li>
<li>Model comparison</li>
<li>Model serialization using Pickle</li>
<li>Building a Flask web application</li>
<li>Deploying ML models as APIs</li>
<li>Creating an interactive prediction interface</li>
</ul>

<h2>👨‍💻 Author</h2>

<p>
<b>Tamil Arasan</b><br>
Machine Learning Enthusiast | Python Developer
</p>
