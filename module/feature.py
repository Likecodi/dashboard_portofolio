import pandas as pd
import numpy as np

class GetDataFeature:
    def __init__ (self, df) :
        self.df = df
        
    
    def recalculate(self) : 
        self.df['revenue'] = self.df['selling_price'] * self.df['qty']
        self.df['profit'] = self.df['revenue'] - self.df['cogs']

        safe_revenue = self.df['revenue'].replace(0, np.nan)
        self.df['margin_pct'] = (self.df['profit']/self.df['revenue']*100).round(2)
        return self
    
    def remove_outlier (self) : 
        self.df = self.df[
            (self.df['qty'].between(1,50)) & (self.df['revenue'].between(1,50_000_000))
        ]
        return self
    
    def add_analytical_feature (self) : 
        self.df['revenue_per_unit'] = (self.df['revenue'] /self.df['qty']).round(0)
        self.df['total_price']      = self.df['revenue'] +self.df['shipping_fee']
        self.df['is_discount']       = (self.df['discount_pct'] > 0).astype(int)
        self.df['is_big_promo']   = self.df['promo_type'].isin(['Flash Sale', 'Bundle']).astype(int)
        return self
    
    def add_ML_feaeture (self) : 
        self.df['markup_ratio'] = self.df['selling_price'] / (self.df['base_price'] + 1)
        self.df = self.df.drop(columns=['selling_price','base_price'])
        return self

    
    def time_feature(self, order) : 
        self.df[order] = pd.to_datetime(self.df[order], format='mixed',dayfirst=True)
        self.df['month_EN'] = self.df[order].dt.month_name()
        self.df['quarter'] = self.df[order].dt.quarter
        self.df['quarter_label'] = 'Q'+ self.df['quarter'].astype(str)
        return self
    
    def get_data(self) : 
        return self.df