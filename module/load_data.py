import pandas as pd
import streamlit as st

from module.cleaner import AllClean
from module.feature import GetDataFeature

class LoadData : 
    def __init__ (self) : 
        self.df = pd.read_excel("data/data.xlsx", sheet_name="raw_data").copy()
    def get_raw_data (self) : 
        df = self.df
        return df
    def get_clean_data (self) : 
        standarize = ['brand', 'region', 'category', 'product', 'channel', 'age_group', 'gender', 'device', 'promo_type']
        df = self.df
        df = (AllClean(df)
          .remove_duplicates('order_id')
          .standarize_columns(standarize)
          .mapping_column()
          .handling_missing_values()
          .get_data()
          )
        df = (GetDataFeature(df)
          .recalculate()
          .remove_outlier()
          .add_ML_feaeture()
          .time_feature('date')
          .get_data()
          )
        return df

@st.cache_data
def load_raw_data() : 
    return LoadData().get_raw_data()

@st.cache_data
def load_clean_data() : 
    return LoadData().get_clean_data()
    






