DEPI Graduation Project - Online Retail II
Customer Behavior Prediction + Sales Dashboard (Flask)
======================================================

What is in this folder
----------------------
app.py                          the Flask app (4 pages)
requirements.txt                the Python packages to install
model\customer_model.pkl        the trained Logistic Regression, saved with joblib
data\                           five small CSV files the dashboard reads
notebooks\project.ipynb         the project notebook (cleaning, EDA, RFM, KMeans, classification)
templates\index.html            page 1: the prediction form
templates\result.html           page 2: the prediction result
templates\dashboard.html        page 3: the sales dashboard and the segments
templates\project.html          page 4: the whole project in six short sections
static\css\style.css            a few style additions
static\js\chart.umd.js          the chart library (Chart.js), stored locally
static\images\logo.svg          the small logo in the menu

Step 1 - Install Python (Windows)
---------------------------------
1. Open https://www.python.org/downloads/ in your browser.
2. Download "Python 3.12" (or any 3.x version) for Windows.
3. Run the installer.
4. IMPORTANT: on the first screen, tick the box "Add python.exe to PATH",
   then click "Install Now".
5. When it finishes, click "Close".

Step 2 - Install the packages
-----------------------------
1. Press the Windows key, type cmd, and open "Command Prompt".
2. Type this line and press Enter:

   pip install flask pandas scikit-learn joblib

3. Wait until it says "Successfully installed ...". You can ignore warnings
   about pip being old.

Step 3 - Put the folder somewhere easy
--------------------------------------
1. Unzip the project so you have one folder named DEPI_Graduation_Project,
   for example: C:\Users\YourName\Desktop\DEPI_Graduation_Project
2. Do not move the files out of their folders. app.py expects model\, data\,
   templates\ and static\ to stay next to it.

Step 4 - Run the app
--------------------
1. In Command Prompt, go to that folder:

   cd %USERPROFILE%\Desktop\DEPI_Graduation_Project

   (If you unzipped it somewhere else, type cd and then your path.)
2. Type:

   python app.py

3. You will see a line like:
   Running on http://127.0.0.1:5000
4. Open your browser (Chrome or Edge) and go to:

   http://127.0.0.1:5000

5. The prediction form opens. Write Recency, Frequency and Monetary, press
   "Predict Customer Behavior", and the result page shows the answer with the
   probability. The menu also has "Dashboard" (the sales dashboard and the
   segments) and "Project" (the whole project in six short sections, useful
   before the discussion).

To stop the app: go back to Command Prompt and press Ctrl + C.

How the prediction works
------------------------
The notebook looks at the last 90 days of the data as the answer window and
builds one row per customer from the data before it: Recency (days since the
last purchase), Frequency (number of invoices) and Monetary (total spent).
The label is 1 if the customer bought again inside the window, 0 if not.
Logistic Regression was the best model on accuracy (about 73%) and it is the
model saved in model\customer_model.pkl. The saved object is one Pipeline
(log1p -> StandardScaler -> LogisticRegression), so app.py only loads it and
calls predict_proba.

If something goes wrong
-----------------------
- "python is not recognized": Python is not on PATH. Reinstall Python and
  tick "Add python.exe to PATH".
- "No module named flask": run the pip install line from Step 2 again.
- "Address already in use": another copy is still running. Close the old
  Command Prompt window, or change the last line of app.py to
  app.run(debug=True, port=5001) and open http://127.0.0.1:5001.
- The page has no colours: Bootstrap comes from the internet, so check the
  connection. The charts still work because Chart.js is inside static\js.
- The pages open but the charts are empty: make sure static\js\chart.umd.js
  was unzipped together with the rest.
