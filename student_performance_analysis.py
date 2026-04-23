import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

# exception handling

def load_data(file_path):
    try:
        df = pd.read_csv(file_path, sep=';')
        print("Data loaded successfully.")
        return df
    except FileNotFoundError:
        print("Error: File not found. Please ensure 'student-mat.csv' is in the same directory.")
        return None
    except PermissionError:
        print("Error: Permission denied. Check file permissions.")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

# display data exploration

def data_exploration(df):
    print("\n=== Data Exploration ===")
    print("First 10 rows:")
    print(df.head(10))
    print("\nLast 5 rows:")
    print(df.tail(5))
    print("\nDataFrame Info:")
    print(df.info())

    print("\nRows where G3 < 10 or absences > 10:")
    for index, row in df.iterrows():
        if row['G3'] < 10 or row['absences'] > 10:
            print(row)
            print("---")

# check missing values

def check_missing_values(df, columns):
    print("\n=== Missing Values Check ===")
    for col in columns:
        missing = df[col].isnull().sum()
        print(f"{col} has {missing} missing values.")

# Manual mean calculation
def manual_mean(values):
    total = 0
    count = 0
    for v in values:
        if pd.notnull(v):
            total += v
            count += 1
    return total / count if count > 0 else 0

# Handling missing values
def handle_missing_values(df, columns):
    print("\n=== Handling Missing Values ===")
    for col in columns:
        mean_val = manual_mean(df[col])
        df[col].fillna(mean_val, inplace=True)
        print(f"Filled missing values in {col} with mean: {mean_val}")

# create new columns

def create_new_columns(df):
    print("\n=== Creating New Columns ===")

    # StudyEfficiency = G3 / studytime (handle division by zero)
    df['StudyEfficiency'] = df.apply(lambda row: row['G3'] / row['studytime'] if row['studytime'] != 0 else 0, axis=1)
    print("Created StudyEfficiency column.")

    # GradeImprovement = G3 - G1
    df['GradeImprovement'] = df['G3'] - df['G1']
    print("Created GradeImprovement column.")

    # FamilySupportScore
    def family_support(row):
        if row['famsup'] == 'yes' and (row['Medu'] + row['Fedu'] >= 6):
            return 'High'
        elif row['famsup'] == 'yes':
            return 'Medium'
        else:
            return 'Low'
    df['FamilySupportScore'] = df.apply(family_support, axis=1)
    print("Created FamilySupportScore column.")

# Parental Education Level
def create_education_level(df):
    print("\n=== Parental Education Level ===")
    df['EducationLevel'] = df.apply(lambda row: 'Low' if (row['Medu'] + row['Fedu']) / 2 <= 2 else 'Medium' if (row['Medu'] + row['Fedu']) / 2 <= 3 else 'High', axis=1)
    print("Created EducationLevel column.")

    # Compare average G3 across categories
    levels = ['Low', 'Medium', 'High']
    for level in levels:
        subset = df[df['EducationLevel'] == level]
        avg_g3 = manual_mean(subset['G3'])
        print(f"Average G3 for {level} Education Level: {avg_g3}")

# Grade distribution
def grade_distribution(df):
    print("\n=== Grade Distribution ===")
    g3_list = df['G3'].tolist()
    fail = 0
    pass_count = 0
    good = 0
    for g in g3_list:
        if g < 10:
            fail += 1
        elif 10 <= g <= 15:
            pass_count += 1
        else:
            good += 1
    print(f"Fail (<10): {fail}")
    print(f"Pass (10-15): {pass_count}")
    print(f"Good (16-20): {good}")
    return fail, pass_count, good

# Function for group by school
def group_by_school(df):
    print("\n=== Group by School ===")
    # Using filter and map
    gp_students = df[df['school'] == 'GP']
    ms_students = df[df['school'] == 'MS']
    gp_efficiency = list(map(lambda row: row['G3'] / row['studytime'] if row['studytime'] != 0 else 0, gp_students.to_dict('records')))
    ms_efficiency = list(map(lambda row: row['G3'] / row['studytime'] if row['studytime'] != 0 else 0, ms_students.to_dict('records')))
    print(f"GP StudyEfficiency (using map): {gp_efficiency[:5]}...")  # Show first 5
    print(f"MS StudyEfficiency (using map): {ms_efficiency[:5]}...")

    # Manual grouping using dictionary and loops
    schools = {}
    for index, row in df.iterrows():
        school = row['school']
        if school not in schools:
            schools[school] = []
        efficiency = row['G3'] / row['studytime'] if row['studytime'] != 0 else 0
        schools[school].append(efficiency)
    for school, efficiencies in schools.items():
        avg_eff = manual_mean(efficiencies)
        print(f"Average StudyEfficiency for {school} (manual): {avg_eff}")

# Manual statistics functions
def manual_median(values):
    sorted_vals = sorted([v for v in values if pd.notnull(v)])
    n = len(sorted_vals)
    if n == 0:
        return 0
    if n % 2 == 1:
        return sorted_vals[n // 2]
    else:
        return (sorted_vals[n // 2 - 1] + sorted_vals[n // 2]) / 2

def manual_mode(values):
    vals = [v for v in values if pd.notnull(v)]
    if not vals:
        return None
    count = Counter(vals)
    return count.most_common(1)[0][0]

def manual_min(values):
    vals = [v for v in values if pd.notnull(v)]
    return min(vals) if vals else 0

def manual_max(values):
    vals = [v for v in values if pd.notnull(v)]
    return max(vals) if vals else 0

# statistics calculation
def statistics_calculation(df, columns):
    print("\n=== Statistics Calculation ===")
    for col in columns:
        vals = df[col].tolist()
        print(f"\n{col}:")
        print(f"Manual Mean: {manual_mean(vals)}")
        print(f"Manual Median: {manual_median(vals)}")
        print(f"Manual Mode: {manual_mode(vals)}")
        print(f"Manual Min: {manual_min(vals)}")
        print(f"Manual Max: {manual_max(vals)}")
        print(f"Pandas Mean: {df[col].mean()}")
        print(f"Pandas Median: {df[col].median()}")
        print(f"Pandas Mode: {df[col].mode().iloc[0] if not df[col].mode().empty else None}")
        print(f"Pandas Min: {df[col].min()}")
        print(f"Pandas Max: {df[col].max()}")

    # Group stats by school, sex, education level
    print("\n=== Grouped Statistics ===")
    groups = {}
    for index, row in df.iterrows():
        key = (row['school'], row['sex'], row['EducationLevel'])
        if key not in groups:
            groups[key] = {c: [] for c in columns}
        for col in columns:
            groups[key][col].append(row[col])
    for key, data in groups.items():
        print(f"\nGroup {key}:")
        for col in columns:
            print(f"{col} Mean: {manual_mean(data[col])}")

# Final report
def generate_report(df, fail, pass_count, good):
    print("\n=== Generating Final Report ===")
    try:
        with open('student_performance_analysis_report.txt', 'w') as f:
            f.write("Student Performance Analysis Report\n")
            f.write("=" * 40 + "\n")
            f.write(f"Total Students: {len(df)}\n")
            f.write(f"Grade Distribution:\n")
            f.write(f"  Fail (<10): {fail}\n")
            f.write(f"  Pass (10-15): {pass_count}\n")
            f.write(f"  Good (16-20): {good}\n")
            f.write("\nAverage G3 by Education Level:\n")
            levels = ['Low', 'Medium', 'High']
            for level in levels:
                subset = df[df['EducationLevel'] == level]
                avg_g3 = manual_mean(subset['G3'])
                f.write(f"  {level}: {avg_g3}\n")
            f.write("\nReport generated successfully.\n")
        print("Report saved to 'student_performance_analysis_report.txt'.")
    except Exception as e:
        print(f"Error writing report: {e}")

# visualization of data 
def visualize_data(df):
    print("\n=== Visualizing Data ===")
    g3_list = df['G3'].tolist()
    fail = 0
    pass_count = 0
    good = 0
    for g in g3_list:
        if g < 10:
            fail += 1
        elif 10 <= g <= 15:
            pass_count += 1
        else:
            good += 1

    categories = ['Fail (<10)', 'Pass (10-15)', 'Good (>15)']
    counts = [fail, pass_count, good]

    plt.figure()
    plt.bar(categories, counts)
    plt.title('Grade Distribution')
    plt.xlabel('Grade Category')
    plt.ylabel('Count')
    plt.grid(True, axis='y')

    # Scatter plot: study time vs final grade
    plt.figure()
    plt.scatter(df['studytime'].tolist(), df['G3'].tolist())
    plt.title('Study Time vs Final Grade')
    plt.xlabel('Study Time')
    plt.ylabel('Final Grade (G3)')
    plt.grid(True)

    # Scatter plot: absences vs final grade
    plt.figure()
    plt.scatter(df['absences'].tolist(), df['G3'].tolist())
    plt.title('Absences vs Final Grade')
    plt.xlabel('Absences')
    plt.ylabel('Final Grade (G3)')
    plt.grid(True)

    # Histogram: final grade distribution
    plt.figure()
    plt.hist(g3_list, bins=10)
    plt.title('Final Grade Distribution')
    plt.xlabel('Final Grade (G3)')
    plt.ylabel('Frequency')
    plt.grid(True)

    plt.tight_layout()
    plt.show()

# Main function
def main():
    file_path = 'student-mat.csv'
    df = load_data(file_path)
    if df is None:
        return

    data_exploration(df)

    columns_to_check = ['G3', 'studytime', 'absences']
    check_missing_values(df, columns_to_check)
    handle_missing_values(df, columns_to_check)

    create_new_columns(df)
    create_education_level(df)

    fail, pass_count, good = grade_distribution(df)

    group_by_school(df)

    stats_columns = ['studytime', 'absences', 'G1', 'G2', 'G3', 'StudyEfficiency']
    statistics_calculation(df, stats_columns)

    generate_report(df, fail, pass_count, good)
    visualize_data(df)

if __name__ == "__main__":
    main()