import streamlit as st
import pickle

class EmployeeLeavePredictor:
    def __init__(self):
        """
        Function Overview: Constructor to load model, features, and scaler.
        Parameters: None
        Purpose: Prepares the class by loading the trained model and tools.
        Description: Reads the model, feature columns, and scaler from pickle files.
        """
        self.model = pickle.load(open("employee_model.pkl", "rb"))
        self.features = pickle.load(open("feature_columns.pkl", "rb"))
        self.scaler = pickle.load(open("scaler.pkl", "rb"))
        self.inputs = {}

    def take_input(self):
        """
        Function Overview: Collect user inputs using Streamlit widgets.
        Parameters: None
        Purpose: Gather values like age, gender, experience, etc. from user.
        Description: Uses selectbox and slider to dynamically take input and stores in self.inputs.
        """
        st.title("Will the Employee Leave?")

        gender = st.selectbox("Gender", ["Male", "Female"])
        benched = st.selectbox("Ever Benched", ["Yes", "No"])
        
        age = st.selectbox("Age", options=["Select"] + list(range(18, 71)), index=0)
        experience = st.selectbox("Experience (Years)", options=["Select"] + list(range(0, 31)), index=0)
        
        edu = st.selectbox("Education", ["Bachelors", "Masters", "PHD"])
        city = st.selectbox("City", ["Bangalore", "Pune", "New Delhi"])
        tier = st.selectbox("Payment Tier", [1, 2, 3])

        self.inputs = {
            'gender': gender,
            'benched': benched,
            'age': age,
            'experience': experience,
            'edu': edu,
            'city': city,
            'tier': tier
        }

    def process_input(self):
        """
        Function Overview: Convert user input into model-ready features.
        Parameters: None
        Purpose: Match user inputs with model’s required format (one-hot encoded).
        Description: Dynamically maps and encodes user inputs using elif logic.
        Returns: Scaled feature array for model prediction.
        """
        data = dict.fromkeys(self.features, 0)
        data['Age'] = self.inputs['age']
        data['Gender'] = 0 if self.inputs['gender'] == "Male" else 1
        data['EverBenched'] = 1 if self.inputs['benched'] == "Yes" else 0
        data['ExperienceInCurrentDomain'] = self.inputs['experience']


        if self.inputs['edu'] == "Masters":
            if 'Education_Masters' in self.features:
                data['Education_Masters'] = 1
        elif self.inputs['edu'] == "PHD":
            if 'Education_PHD' in self.features:
                data['Education_PHD'] = 1

        if self.inputs['city'] == "New Delhi":
            if 'City_New Delhi' in self.features:
                data['City_New Delhi'] = 1
        elif self.inputs['city'] == "Pune":
            if 'City_Pune' in self.features:
                data['City_Pune'] = 1

        if self.inputs['tier'] == 2:
            if 'PaymentTier_2' in self.features:
                data['PaymentTier_2'] = 1
        elif self.inputs['tier'] == 3:
            if 'PaymentTier_3' in self.features:
                data['PaymentTier_3'] = 1

        input_list = [data[col] for col in self.features]
        return self.scaler.transform([input_list])

    def predict(self):
        """
        Function Overview: Predict employee leave based on processed input.
        Parameters: None
        Purpose: Make prediction using trained model and display it.
        Description: Gets scaled input, uses model to predict, and shows result in Streamlit.
        """
        final_input = self.process_input()
        prediction = self.model.predict(final_input)

        if prediction[0] == 1:
            st.error("Prediction: Employee May Leave")
        else:
            st.success("Prediction: Employee Will Stay")

    def run(self):
        """
        Function Overview: Main runner to handle app logic.
        Parameters: None
        Purpose: Controls UI flow from input to prediction.
        Description: Gets input, and if 'Predict' is pressed, calls prediction method.
        """
        self.take_input()
        if st.button("Predict"):
            self.predict()

if __name__ == "__main__":
    app = EmployeeLeavePredictor()
    app.run()
