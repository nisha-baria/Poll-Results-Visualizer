import pandas as pd
import os

base_path = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(base_path, '..', 'data') if 'src' in base_path else os.path.join(base_path, 'data')

# Create data folder if not exists
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

# Create a sample CSV
data = {
    'Respondent_ID': range(1, 21),
    'Age_Group': ['18-24', '25-34', '35-44', '45+'] * 5,
    'Preferred_Tech': ['Python', 'Java', 'JavaScript', 'Rust'] * 5,
    'Satisfaction_Score': [5, 4, 3, 5, 2] * 4,
    'Feedback': ['Great', 'Good', 'Needs improvement', 'Excellent', 'Average'] * 4
}

df = pd.DataFrame(data)
file_path = os.path.join(data_dir, 'poll_data.csv')
df.to_csv(file_path, index=False)

print(f"✅ CSV file created successfully at: {file_path}")