"""
DEPI Graduation Project - Online Retail II
Sales dashboard, customer segments and a repeat-purchase prediction.

Run it with:   python app.py
Then open:     http://127.0.0.1:5000
"""

import os

import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Paths are built from this file's folder, so the app works from any place.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_PATH = os.path.join(BASE_DIR, "model", "customer_model.pkl")

# The model is loaded once, when the app starts.
model = joblib.load(MODEL_PATH)
FEATURES = ["Recency", "Frequency", "Monetary"]

# All the numbers on the pages. They were made once from the notebook, so the
# app starts in a second and never needs the 45 MB Excel file.
kpis = pd.read_csv(os.path.join(DATA_DIR, "kpis.csv"))
monthly = pd.read_csv(os.path.join(DATA_DIR, "monthly_revenue.csv"))
countries = pd.read_csv(os.path.join(DATA_DIR, "top_countries.csv"))
clusters = pd.read_csv(os.path.join(DATA_DIR, "cluster_summary.csv"))
points = pd.read_csv(os.path.join(DATA_DIR, "cluster_points.csv"))
cleaning = pd.read_csv(os.path.join(DATA_DIR, "cleaning_counts.csv"))
top_products = pd.read_csv(os.path.join(DATA_DIR, "top_products.csv"))
k_scores = pd.read_csv(os.path.join(DATA_DIR, "k_scores.csv"))
facts_table = pd.read_csv(os.path.join(DATA_DIR, "facts.csv"))
facts = dict(zip(facts_table["key"], facts_table["value"]))


@app.route("/")
def index():
    """Page 1: the prediction form."""
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """Read the three numbers, ask the model, show the answer."""
    try:
        recency = float(request.form["recency"])
        frequency = float(request.form["frequency"])
        monetary = float(request.form["monetary"])
    except ValueError:
        return render_template("index.html", error="Please write numbers only.")

    # One row with the same three columns the model was trained on.
    customer = pd.DataFrame([[recency, frequency, monetary]], columns=FEATURES)

    # predict_proba gives the probability of "will buy again".
    probability = float(model.predict_proba(customer)[0][1])
    will_buy = probability >= 0.5

    return render_template(
        "result.html",
        recency=recency,
        frequency=frequency,
        monetary=monetary,
        probability=round(probability * 100, 1),
        will_buy=will_buy,
    )


@app.route("/dashboard")
def dashboard():
    """Page 2: the sales dashboard and the customer segments."""
    values = dict(zip(kpis["KPI"], kpis["Value"]))
    return render_template(
        "dashboard.html",
        revenue=values["Total Sales"],
        invoices=int(values["Invoices"]),
        customers=int(values["Customers"]),
        aov=values["Average Order Value"],
        months=monthly["Month"].tolist(),
        monthly_revenue=monthly["Revenue"].tolist(),
        countries=countries["Country"].tolist(),
        country_revenue=countries["Revenue"].tolist(),
        clusters=clusters.to_dict("records"),
        names=clusters["Cluster_Name"].tolist(),
        avg_monetary=clusters["Avg_Monetary"].tolist(),
        points=points.to_dict("records"),
    )


@app.route("/project")
def project():
    """Page 3: the whole project in six short sections."""
    values = dict(zip(kpis["KPI"], kpis["Value"]))
    return render_template(
        "project.html",
        facts=facts,
        revenue=values["Total Sales"],
        invoices=int(values["Invoices"]),
        customers=int(values["Customers"]),
        aov=values["Average Order Value"],
        months=monthly["Month"].tolist(),
        monthly_revenue=monthly["Revenue"].tolist(),
        cleaning=cleaning.to_dict("records"),
        top_products=top_products.to_dict("records"),
        ks=k_scores["k"].tolist(),
        inertia=k_scores["inertia"].tolist(),
        silhouette=k_scores["silhouette"].tolist(),
        clusters=clusters.to_dict("records"),
    )


if __name__ == "__main__":
    app.run(debug=True)
