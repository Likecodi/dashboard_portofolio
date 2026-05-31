import pandas as pd 
import numpy as np 
import plotly.graph_objects as go 

class DataQualityCheck : 
    def __init__ (self, df) :
        self.df = df
        self.bins = np.linspace(0, self.df['revenue'].quantile(0.98), 35)
        self.size = self.bins[1]-self.bins[0]
    def get_distribution (self) : 
        fig = go.Figure()
        fig.add_trace(
            go.Histogram(
                x=self.df['revenue'],
                xbins=dict(
                    start=self.bins.min(),
                    end=self.bins.max(),
                    size=self.size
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
        fig.update_layout(
            title='Revenue Distribution',
            bargap=0.05,
            xaxis_title="Revenue",
            yaxis_title="Frequence",
            xaxis=dict(
                tickformat="~s"
            ),
            hovermode='x unified'
        )
        return fig 
    def get_box (self) : 
        fig = go.Figure()
        fig.add_trace(
            go.Box(
                y=self.df['revenue'],
                name="Revenue",
                marker=dict(
                    color='#14B8A6',
                    size=4
                ),
                line=dict(
                    color='#0F766E',
                    width=1.5
                ),
                fillcolor='rgba(20,184,166,0.35)',
                boxpoints='outliers',
                jitter=0.25,
                pointpos=0,
                opacity=0.7
            )
        )
        fig.update_layout(
            title="Revenue Outlier Distribution",
            yaxis_title="Revenue",
            showlegend=False
        ),
        fig.update_yaxes(
            type='log',
            tickformat='~s'
        )
        return fig 