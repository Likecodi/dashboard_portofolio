import pandas as pd 
import numpy as np
import plotly.graph_objects as go 

class FourthSection : 
    def __init__(self,df) : 
        self.df = df
        self.revenue_k = self.df['revenue']/1000
    def Revvenue_Per_Gender (self) : 
        gender_colors = {
            'Male' : '#00FFFF',
            'Female' : '#00FA9A'
        }
        bins = np.linspace(0, self.df['revenue'].quantile(0.98)/1000, 25)
        fig = go.Figure()
        for gender, color in gender_colors.items() : 
            subset = self.df[self.df['gender']==gender]['revenue']/1000
            fig.add_trace(
                go.Histogram(
                    x=subset,
                    xbins=dict(
                        start=bins.min(),
                        end=bins.max(),
                        size=bins[1] - bins[0]
                    ),
                    name=f'{gender} (n = {len(subset)})',
                    opacity=0.60,
                    marker=dict(
                        color=color
                    )
                )
            )
            fig.add_vline(
                x=subset.mean(),
                line_color='#FBBF24',
                line_dash ='dash',
                line_width=2,
                annotation_text=f'Mean : Rp {subset.mean():.0f}K',
                annotation_position='top right'
            )
        fig.update_layout(
            title="Revenue Distribution by Gender",
            xaxis_title="Revenue (Rp ... K)",
            yaxis_title="Transaction Count",
            bargap=0.3,
            height=500
        )
        return fig 
    def Revenue_Per_Transaction (self) : 
        bins = np.linspace(0, self.df['revenue'].quantile(0.98)/1000, 35)

        mean_r = self.revenue_k.mean()
        med_r = self.revenue_k.median()
        p75 = self.revenue_k.quantile(0.75)

        fig = go.Figure()
        fig.add_trace(
            go.Histogram(
                x=self.revenue_k,
                xbins=dict(
                    start=bins.min(),
                    end=bins.max(),
                    size=bins[1]-bins[0]
                ),
                marker=dict(
                    color='#60A5FA',
                    line=dict(
                        color='#1E3A5F',
                        width=0.4
                    )
                    
                ),
                opacity=0.45,
                name='Revenue Distribution'
            )
        )
        fig.add_vline(
            x=mean_r,
            line_color='#FBBF24',
            line_dash ='dash',
            line_width=2,
            annotation_text=f'Mean : Rp {mean_r:.0f}K',
            annotation_position='top right'
            )
        fig.add_vline(
            x=med_r,
            line_color='#FBBF24',
            line_dash ='dash',
            line_width=2,
            annotation_text=f'Median : Rp {med_r:.0f}K',
            annotation_position='top left'
        )
        fig.add_vline(
            x=p75,
            line_color='#FBBF24',
            line_dash ='dash',
            line_width=1.5,
            annotation_text=f'P75 : Rp {p75:.0f}K',
            annotation_position='bottom right'
        )
        fig.update_layout(
            title="Revenue Distribution",
            xaxis_title="Revenue (Rp ... K)",
            yaxis_title="Transaction Count",
            bargap=0.3,
            height=500
        )
        return fig 
    def Revenue_Per_Device (self) : 
        device_colors = {
            'Mobile':'#00FFFF',
            'Desktop':'#0D98BA',
            'Tablet':'#00CEC8'
            }
        bins = np.linspace(0, self.df['revenue'].quantile(0.98)/1000, 25)
        fig = go.Figure()
        for dev, color in device_colors.items() : 
            subset = self.df[self.df['device']==dev]['revenue']/1000
            fig.add_trace(
                go.Histogram(
                    x=subset,
                    xbins=dict(
                        start=bins.min(),
                        end=bins.max(),
                        size=bins[1] - bins[0]
                    ),
                    name=f'{dev} (n = {len(subset)})',
                    opacity=0.60,
                    marker=dict(
                        color=color
                    )
                )
            )
        fig.update_layout(
            title="Revenue Distribution by Device",
            xaxis_title="Revenue (Rp ... K)",
            yaxis_title="Transaction Count",
            barmode='overlay',
            bargap=0.3,
            height=500
        )
        return fig