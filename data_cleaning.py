import pandas as pd
import chardet


def detect_encoding(file):
    with open(file, 'rb') as f:
        result = chardet.detect(f.read())
    return result['encoding']


# Load the CSV files with detected encodings
def load_data(file_path, delimiter):
    encoding = detect_encoding(file_path)
    return pd.read_csv(file_path, delimiter=delimiter, encoding=encoding)


Q_A_data = load_data('data/Q_A.csv', ',')
Answer_data = load_data('data/Answer.csv', ',')
U_data = load_data('data/U.csv', ',')
Questions_data = load_data('data/Questions.txt', ',')
tags_data = load_data('data/tags.txt', '\t')
user_badge_data = load_data('data/user_badge.txt', ',')


# Function to clean the dataframes
def clean_df(df, reference_df=None):
    df = df.drop_duplicates()
    for col in df.columns:
        if col in ['Id', 'QId', 'AId', 'OwnerUserId']:
            df = df[df[col] > 0]

    if reference_df is not None:
        df = df.dropna(subset=[col for col in reference_df.columns if col != 'ClosedDate'])
    else:
        df = df.dropna()

    return df


# Clean and save the dataframes
def save_cleaned_df(df, filename, reference_df=None):
    cleaned_df = clean_df(df, reference_df)
    cleaned_df.to_csv(filename, index=False, encoding='utf-8')


print(Answer_data.head())

save_cleaned_df(Answer_data, 'cleaned/answer.csv', Answer_data)
save_cleaned_df(Q_A_data, 'cleaned/qa.csv', Q_A_data)
save_cleaned_df(Questions_data, 'cleaned/questions.csv', Questions_data)
save_cleaned_df(tags_data, 'cleaned/tags.csv', tags_data)
save_cleaned_df(U_data, 'cleaned/u.csv', U_data)
save_cleaned_df(user_badge_data, 'cleaned/user.csv', user_badge_data)
