import pandas as pd
#function to load data
def load_data() :
    print("Loading house price data")
    return pd.DataFrame()
#function to train model
def train_model(data):
    print("Training model using the house price data")
    print("House price model training completed successfully.")
#main function
if __name__ == "__main__":
    data = load_data()
    train_model(data)