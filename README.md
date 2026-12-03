
# EstateIQ - House Price Prediction Using Machine Learning

## Project Overview

EstateIQ is a Machine Learning-based web application that predicts residential house prices based on various property features.

Users can enter property details such as bedrooms, bathrooms, living area, lot area, property condition, construction year, renovation year, and city. The system processes these details using a trained Machine Learning Regression Model and displays the estimated property price.

## Objectives

- To predict house prices using Machine Learning.
- To analyze the factors influencing property prices.
- To develop a user-friendly web application.
- To provide quick property price estimations.

## Features

- User-friendly web interface.
- Property details input form.
- City-based property selection.
- Machine Learning-based price prediction.
- Instant prediction results.
- Responsive design.
- Luxury Black and Gold theme.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Framework |
| HTML | Frontend Structure |
| CSS | Frontend Styling |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning |

## Input Features

1. Bedrooms
2. Bathrooms
3. Living Area (Sqft)
4. Lot Area (Sqft)
5. Number of Floors
6. Waterfront Property
7. Property View
8. Property Condition
9. Above Ground Area (Sqft)
10. Basement Area (Sqft)
11. Year Built
12. Year Renovated
13. City

## Project Structure

```text
EstateIQ/
│
├── app.py
├── house_price_prediction.pkl
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd EstateIQ
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000/
```

## Working Process

1. User enters property details.
2. Details are submitted to the Flask backend.
3. Flask processes the input data.
4. The trained Machine Learning model predicts the house price.
5. The estimated price is displayed on the webpage.

## Machine Learning Model

The project uses a trained Regression Model to estimate house prices based on property features.

The trained model is saved as:

`house_price_prediction.pkl`

## Expected Output

The application displays the estimated property value based on the entered property details.

Example:

```text
Estimated Property Value: $450,000
```

*Note: This is an illustrative example.*

## Future Enhancements

- Improve prediction accuracy.
- Integrate interactive maps.
- Add property price comparison.
- Include data visualization.
- Deploy the application online.

## Project Information

- **Project Name:** EstateIQ
- **Domain:** Machine Learning
- **Project Type:** Web-Based Application
- **Purpose:** House Price Prediction

---

**EstateIQ - Intelligent Real Estate Valuation Platform**
